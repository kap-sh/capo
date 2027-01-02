"""Generated from Smithy shape ``com.amazonaws.securityagent#Category``."""

from typing_extensions import NotRequired, TypedDict


class Category(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>The name of the category.</p>"""
    is_primary: NotRequired["bool"]
    """<p>Indicates whether this is the primary category for the task.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Category:
    out: Category = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("isPrimary") is not None:
        out["is_primary"] = data["isPrimary"]
    return out
