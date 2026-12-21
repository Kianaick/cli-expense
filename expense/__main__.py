"""支持 `python -m expense` 的方式运行。"""

import sys

from .cli import main

if __name__ == "__main__":
    sys.exit(main())
