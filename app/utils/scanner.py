import socket
from typing import List, Dict, Optional
from datetime import datetime
from fastapi import HTTPException
from app.config.loggin_config import logger
from app.models.port_scan_mode import PortScanResult, ScanStatistics, PortStatus,ScanResponse
from app.utils.port_utils import get_service_name  # 直接导入

class PortScanner:
    """端口扫描器"""
    
    def __init__(self, timeout: float = 0.1):
        self.timeout = timeout
 

    def _scan_single_port(self, target: str, port: int) -> PortScanResult:
        """扫描单个端口，返回 PortScanResult 对象"""
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.settimeout(self.timeout)
                result = sock.connect_ex((target, port))
                
                if result == 0:
                    service = get_service_name(port)
                    logger.info(f"✓ 开放端口: {port} ({service})")
                    return PortScanResult(
                        port=port,
                        service=service,
                        status=PortStatus.OPEN
                    )
                else:
                    return PortScanResult(
                        port=port,
                        service=get_service_name(port),
                        status=PortStatus.CLOSED
                    )
                    
        except socket.gaierror as e:
            logger.error(f"✗ 域名解析失败: {target}")
            raise  # 域名解析失败直接向上抛出
            
        except socket.timeout:
            logger.warning(f"⚠ 端口 {port} 连接超时")
            return PortScanResult(
                port=port,
                service=get_service_name(port),
                status=PortStatus.FILTERED,
                error_message="Connection timeout"
            )
            
        except Exception as e:
            logger.error(f"✗ 端口 {port} 扫描异常: {str(e)}")
            return PortScanResult(
                port=port,
                service=get_service_name(port),
                status=PortStatus.ERROR,
                error_message=str(e)
            )
        
    def scan(self, target: str, ports: List[int]) -> ScanResponse:
            """执行端口扫描，返回 ScanResponse 对象"""
            start_time = datetime.now()
            
            # 初始化结果
            open_ports: List[PortScanResult] = []
            statistics = ScanStatistics()
            
            logger.info(f"开始扫描目标: {target} | 端口数量: {len(ports)}")
            
            # 扫描所有端口
            for port in ports:
                try:
                    result = self._scan_single_port(target, port)
                    statistics.increment(result.status)
                    
                    if result.status == PortStatus.OPEN:
                        open_ports.append(result)
                        
                except socket.gaierror:
                    # 域名解析失败，直接终止扫描
                    raise HTTPException(
                        status_code=400, 
                        detail="无法解析目标地址,请检查域名或IP是否正确"
                    )
            
            # 计算耗时
            duration = (datetime.now() - start_time).total_seconds()
            scan_time = datetime.now()
            
            # 记录扫描完成日志
            logger.info(
                f"扫描完成 | 目标: {target} | "
                f"开放: {statistics.open_count} | "
                f"关闭: {statistics.closed_count} | "
                f"过滤: {statistics.filtered_count} | "
                f"错误: {statistics.error_count} | "
                f"耗时: {duration:.2f}秒"
            )
            
            # 返回 ScanResponse 对象
            return ScanResponse(
                target=target,
                open_ports=open_ports,
                statistics=statistics,
                duration_seconds=round(duration, 2),
                scan_time=scan_time.strftime("%Y-%m-%d %H:%M:%S"),
                message=f"扫描完成，发现 {statistics.open_count} 个开放端口，耗时 {duration:.2f} 秒"
            )