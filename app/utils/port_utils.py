from typing import List
def get_service_name(port: int) -> str:
    """返回常见端口对应的服务名称"""
    services = {
        # 文件传输
        20: "FTP-Data", 21: "FTP", 69: "TFTP",
        # 远程访问
        22: "SSH", 23: "Telnet", 3389: "RDP",
        # 邮件服务
        25: "SMTP", 110: "POP3", 143: "IMAP", 587: "SMTP-TLS",
        # Web服务
        80: "HTTP", 443: "HTTPS", 8080: "HTTP-Proxy", 8443: "HTTPS-Alt",
        # 数据库
        1433: "SQL-Server", 3306: "MySQL", 5432: "PostgreSQL",
        6379: "Redis", 27017: "MongoDB", 9200: "Elasticsearch",
        # 网络服务
        53: "DNS", 67: "DHCP", 68: "DHCP", 123: "NTP",
        161: "SNMP", 389: "LDAP", 636: "LDAPS",
        # 其他
        22: "SSH", 873: "Rsync", 3306: "MySQL"
    }
    return services.get(port, "Unknown")

def parse_port_range(port_range: str) -> List[int]:
    """解析 '22-443' 或 '443-22' 这样的端口范围，自动处理顺序错误"""
    try:
        start,end = port_range.strip().split('-')
        start, end = map(int, [start, end])
        start, end = sorted([start, end])
        # 限制端口有效范围（1 ~ 65535）
        start = max(1, start)
        end = min(65535, end)
        return list(range(start, end + 1))
    except Exception as e:
        # logger.warning(f"端口范围解析失败: {port_range} | 错误: {e}")
        return []
