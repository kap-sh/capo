"""Generated from Smithy shape ``com.amazonaws.securityhub#ResourceTag``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class ResourceTag(TypedDict, closed=True):
    key: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The identifier or name of the tag.</p>"""
    value: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The data associated with the tag key.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceTag:
    out: ResourceTag = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
