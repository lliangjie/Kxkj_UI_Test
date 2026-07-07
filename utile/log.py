import os
from loguru import logger

from config import LOG_PATH

# 1) 移除默认的 handler（避免重复输出）
logger.remove()

# 2) 控制台输出
logger.add(
    sink=lambda msg: print(msg, end=""),
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
           "<level>{level: <8}</level> | "
           "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
           "<level>{message}</level>",
    level="DEBUG",
    colorize=True
)

# 3) 文件输出（按大小滚动）
log_dir = LOG_PATH
os.makedirs(log_dir, exist_ok=True)

logger.add(
    f"{log_dir}/{{time:YYYY-MM-DD}}.log",      # 按天切割
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
    level="INFO",
    rotation="500 MB",      # 单文件超过 500MB 自动切
    retention="10 days",    # 保留 10 天
    compression="zip",      # 历史日志压缩
    encoding="utf-8"
)

# 4) 错误日志单独存一份
logger.add(
    f"{log_dir}/error.log",
    level="ERROR",
    rotation="100 MB",
    retention="30 days",
    encoding="utf-8"
)

if __name__ == '__main__':
    logger.info('hello')
    logger.error('error')