import os
import asyncio
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"), override=True)
import _app_core

if __name__ == "__main__":
    try:
        asyncio.run(_app_core.main())
    except KeyboardInterrupt:
        _app_core.print_warning("SG Web System stopped.")
