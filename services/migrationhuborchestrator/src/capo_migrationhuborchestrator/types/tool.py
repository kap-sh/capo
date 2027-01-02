"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#Tool``."""

from typing_extensions import NotRequired, TypedDict


class Tool(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>The name of an AWS service. </p>"""
    url: NotRequired["str"]
    """<p>The URL of an AWS service.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Tool:
    out: Tool = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("url") is not None:
        out["url"] = data["url"]
    return out
