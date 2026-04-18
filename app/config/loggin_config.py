import logging

def setup_logger(name: str = "scan_logger", log_file: str = "scan.log") -> logging.Logger:
    """配置并返回logger实例"""
    logger = logging.getLogger(name)
    
    # 避免重复添加handler
    if logger.handlers:
        return logger
    
    logger.setLevel(logging.INFO)
    
    # 日志格式
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
      
    # 控制台处理器
    stream_handler = logging.StreamHandler()
    stream_handler.setFormatter(formatter)

    logger.addHandler(stream_handler)
    
    return logger

# 创建默认logger实例
logger = setup_logger()