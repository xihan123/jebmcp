import argparse

try:
    from .server import mcp
except ImportError:
    from server import mcp


def main():
    parser = argparse.ArgumentParser(description="JEB Pro MCP remote server")
    parser.add_argument(
        "--transport",
        choices=["http", "streamable-http", "sse"],
        default="http",
        help="MCP transport to expose. The default http transport is streamable HTTP.",
    )
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=16160)
    parser.add_argument("--path", default="/mcp")
    args = parser.parse_args()

    mcp.run(
        transport=args.transport,
        host=args.host,
        port=args.port,
        path=args.path,
    )


if __name__ == "__main__":
    main()
