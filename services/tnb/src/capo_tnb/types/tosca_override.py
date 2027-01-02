"""Generated from Smithy shape ``com.amazonaws.tnb#ToscaOverride``."""

from typing_extensions import NotRequired, TypedDict


class ToscaOverride(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>Name of the TOSCA override.</p>"""
    default_value: NotRequired["str"]
    """<p>Default value for the override.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ToscaOverride:
    out: ToscaOverride = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("defaultValue") is not None:
        out["default_value"] = data["defaultValue"]
    return out
