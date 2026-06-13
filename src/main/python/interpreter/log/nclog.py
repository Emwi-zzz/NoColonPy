import sys
from .error import Error

class Log:
    pass

def nclog(body) -> None:
    if isinstance(body, Error):
        sys.exit(body.message)
    else:
        print(str(body))
