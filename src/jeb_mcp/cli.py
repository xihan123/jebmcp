import argparse
from importlib.resources import files


def get_plugin_path() -> str:
    """Return the installed JEB-side plugin script path."""
    return str(files("jeb_mcp") / "MCP.py")


def print_plugin_path() -> None:
    """Print the installed JEB-side plugin script path."""
    print(get_plugin_path())


def run_stdio() -> None:
    from .server import mcp

    mcp.run(transport="stdio")


def run_remote(args: argparse.Namespace) -> None:
    from .server import mcp

    mcp.run(
        transport=args.transport,
        host=args.host,
        port=args.port,
        path=args.path,
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="jeb-mcp",
        description="JEB Pro MCP command line interface",
    )
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("stdio", help="run the stdio MCP server")
    subparsers.add_parser("plugin-path", help="print the JEB-side MCP.py path")

    remote_parser = subparsers.add_parser("remote", help="run the HTTP/SSE MCP server")
    remote_parser.add_argument(
        "--transport",
        choices=["http", "streamable-http", "sse"],
        default="http",
        help="MCP transport to expose. The default http transport is streamable HTTP.",
    )
    remote_parser.add_argument("--host", default="127.0.0.1")
    remote_parser.add_argument("--port", type=int, default=16160)
    remote_parser.add_argument("--path", default="/mcp")

    args = parser.parse_args()

    if args.command in (None, "stdio"):
        run_stdio()
    elif args.command == "plugin-path":
        print_plugin_path()
    elif args.command == "remote":
        run_remote(args)
