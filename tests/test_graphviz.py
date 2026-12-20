"""Tests for the Graphviz installation."""

import importlib
import shutil
import subprocess


def test_graphviz_python_package_installed() -> None:
    """Verify that the Graphviz Python package is installed."""
    module = importlib.import_module("graphviz")

    assert module.__version__


def test_graphviz_executable_installed() -> None:
    """Verify that the Graphviz executable is available."""
    executable = shutil.which("dot")

    assert executable is not None

    result = subprocess.run(
        [executable, "-V"],
        capture_output=True,
        text=True,
        check=True,
    )

    assert "graphviz" in result.stderr.lower()


def test_graphviz_renders_svg() -> None:
    """Verify that Graphviz can render a graph as SVG."""
    from graphviz import Digraph

    graph = Digraph()
    graph.node("A", "Node A")
    graph.node("B", "Node B")
    graph.edge("A", "B")

    output = graph.pipe(format="svg")

    assert b"<svg" in output
    assert b"Node A" in output
    assert b"Node B" in output
