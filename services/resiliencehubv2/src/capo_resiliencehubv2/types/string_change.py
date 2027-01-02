"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#StringChange``."""

from typing_extensions import NotRequired, TypedDict


class StringChange(TypedDict, closed=True):
    old_value: NotRequired["str"]
    """<p>The old value.</p>"""
    new_value: NotRequired["str"]
    """<p>The new value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StringChange:
    out: StringChange = {}  # type: ignore[typeddict-item]
    if data.get("oldValue") is not None:
        out["old_value"] = data["oldValue"]
    if data.get("newValue") is not None:
        out["new_value"] = data["newValue"]
    return out
