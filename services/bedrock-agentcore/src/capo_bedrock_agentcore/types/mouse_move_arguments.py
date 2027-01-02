"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#MouseMoveArguments``."""

from typing_extensions import TypedDict


class MouseMoveArguments(TypedDict, closed=True):
    x: "int"
    """<p>The target X coordinate on screen.</p>"""
    y: "int"
    """<p>The target Y coordinate on screen.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MouseMoveArguments) -> dict:
    out: dict = {}
    out["x"] = value["x"]
    out["y"] = value["y"]
    return out
