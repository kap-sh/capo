"""Generated from Smithy shape ``com.amazonaws.braket#ActionMetadata``."""

from typing_extensions import NotRequired, TypedDict


class ActionMetadata(TypedDict, closed=True):
    action_type: "str"
    """<p>The type of action associated with the quantum task.</p>"""
    program_count: NotRequired["int"]
    """<p>The number of programs in a program set. This is only available for a program set.</p>"""
    executable_count: NotRequired["int"]
    """<p>The number of executables in a program set. This is only available for a program set.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ActionMetadata:
    out: ActionMetadata = {}  # type: ignore[typeddict-item]
    if data.get("actionType") is not None:
        out["action_type"] = data["actionType"]
    else:
        out["action_type"] = ""
    if data.get("programCount") is not None:
        out["program_count"] = data["programCount"]
    if data.get("executableCount") is not None:
        out["executable_count"] = data["executableCount"]
    return out
