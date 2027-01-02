"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#MouseDragArguments``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.mouse_button


class MouseDragArguments(TypedDict, closed=True):
    end_x: "int"
    """<p>The ending X coordinate for the drag.</p>"""
    end_y: "int"
    """<p>The ending Y coordinate for the drag.</p>"""
    start_x: "int"
    """<p>The starting X coordinate for the drag.</p>"""
    start_y: "int"
    """<p>The starting Y coordinate for the drag.</p>"""
    button: NotRequired["capo_bedrock_agentcore.types.mouse_button.MouseButton"]
    """<p>The mouse button to use for the drag. Defaults to <code>LEFT</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MouseDragArguments) -> dict:
    out: dict = {}
    out["endX"] = value["end_x"]
    out["endY"] = value["end_y"]
    out["startX"] = value["start_x"]
    out["startY"] = value["start_y"]
    if "button" in value:
        import capo_bedrock_agentcore.types.mouse_button

        out["button"] = capo_bedrock_agentcore.types.mouse_button._serialize_json(
            value["button"]
        )
    return out
