from pydantic import BaseModel
from typing import List,Optional,Dict
from enum import Enum

class PortStatus(str, Enum):
    OPEN = "open"
    CLOSED = "closed"
    FILTERED = "filtered"
    ERROR = "error"
class PortScanResult(BaseModel):
    """单个端口扫描结果"""
    port: int
    service: str
    status: PortStatus
    error_message: Optional[str] = None

class ScanStatistics(BaseModel):
    """扫描统计信息"""
    total_scanned: int = 0
    open_count: int = 0
    closed_count: int = 0
    filtered_count: int = 0
    error_count: int = 0
    
    def increment(self,status):
      if status == PortStatus.OPEN:
        self.increment_open()
      elif status == PortStatus.CLOSED:
        self.increment_closed()
      elif status == PortStatus.FILTERED:
        self.increment_filtered()
      elif status == PortStatus.ERROR:
        self.increment_error()
    def increment_open(self):
        self.open_count += 1
        self.total_scanned += 1
    
    def increment_closed(self):
        self.closed_count += 1
        self.total_scanned += 1
    
    def increment_filtered(self):
        self.filtered_count += 1
        self.total_scanned += 1
    
    def increment_error(self):
        self.error_count += 1
        self.total_scanned += 1

class ScanRequest(BaseModel):
  target:str ='127.0.0.1' # 要扫描的 IP 或域名 
  ports: Optional[List[int]] = [] # 默认常见端口
  port_range: Optional[str] = ''  # 新增：支持 "1-1000" 格式

class ScanResponse(BaseModel):
    """扫描响应结果"""
    target: str
    open_ports: List[PortScanResult]
    statistics: ScanStatistics
    duration_seconds: float
    scan_time: str
    message: str