from fastapi import FastAPI
from datetime import datetime
from app.models.port_scan_mode import ScanRequest, ScanResponse
from app.utils.scanner import PortScanner  
from app.config.cors_config import setup_cors
from app.config.loggin_config import logger
from app.utils.port_utils import  parse_port_range


app= FastAPI(title='security_dashbord',version='0.0.1')

setup_cors(app)

@app.get('/')
def home():
   return {
        "name": "Security Dashboard API",
        "version": "0.0.1",
        "status": "operational",
        "message": "Security Dashboard is running! 🚀",
        "links": {
            "documentation": "/docs",
            "redoc": "/redoc",
        },
        "timestamp": datetime.now().isoformat()
    }

@app.post("/scan",response_model=ScanResponse)
async def scan_ports(request:ScanRequest):
  # 处理端口列表
  ports_to_scan = request.ports
  if not ports_to_scan and request.port_range:
      ports_to_scan = parse_port_range(request.port_range)
  if not ports_to_scan:
      ports_to_scan = [80, 443, 22, 3306, 5432, 8080]

  logger.info(f"开始扫描目标: {request.target} | 端口数量: {len(ports_to_scan)}")
  scanner = PortScanner(timeout=0.1)  # 创建实例
  result = scanner.scan(request.target, ports_to_scan)  # 调用实例方法
  return result
 
if __name__ == "__main__":
    print("启动命令:uvicorn app.main:app --reload")