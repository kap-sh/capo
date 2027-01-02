"""Generated from Smithy shape ``com.amazonaws.datazone#NameIdentifier``."""

from typing_extensions import NotRequired, TypedDict


class NameIdentifier(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>The name in the name identifier.</p>"""
    namespace: NotRequired["str"]
    """<p>The namespace in the name identifier.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NameIdentifier:
    out: NameIdentifier = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("namespace") is not None:
        out["namespace"] = data["namespace"]
    return out
