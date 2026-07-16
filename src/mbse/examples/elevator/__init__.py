"""Packaged elevator example for the MBSE web viewer."""

from __future__ import annotations

import argparse
from pathlib import Path

from mbse_web_viewer.server.http_server import RunningViewerServer
from mbse_web_viewer.server.viewer_app import startProjectViewerServerFromProjectPath


def getProjectPath() -> Path:
  """Return the packaged elevator project file."""

  return Path(__file__).with_name("project.json")


def startViewer(
  *,
  host: str = "127.0.0.1",
  port: int = 0,
  open_browser: bool = False,
) -> RunningViewerServer:
  """Start the local viewer for the packaged elevator example."""

  return startProjectViewerServerFromProjectPath(
    getProjectPath(),
    host=host,
    port=port,
    open_browser=open_browser,
  )


def main(argv: list[str] | None = None) -> int:
  """Launch the packaged elevator example from the command line."""

  parser = argparse.ArgumentParser(description="Launch the MBSE elevator example.")
  parser.add_argument("--host", default="127.0.0.1")
  parser.add_argument("--port", default=0, type=int)
  parser.add_argument("--open-browser", action="store_true")
  args = parser.parse_args(argv)

  server = startViewer(
    host=args.host,
    port=args.port,
    open_browser=args.open_browser,
  )
  print(server.base_url)
  try:
    server.waitUntilStopped()
  except KeyboardInterrupt:
    server.close()
  return 0
