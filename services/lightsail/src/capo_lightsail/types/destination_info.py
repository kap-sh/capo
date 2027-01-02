"""Generated from Smithy shape ``com.amazonaws.lightsail#DestinationInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.non_empty_string


class DestinationInfo(TypedDict, closed=True):
    id: NotRequired["capo_lightsail.types.non_empty_string.NonEmptyString"]
    """<p>The ID of the resource created at the destination.</p>"""
    service: NotRequired["capo_lightsail.types.non_empty_string.NonEmptyString"]
    """<p>The destination service of the record.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DestinationInfo:
    out: DestinationInfo = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("service") is not None:
        out["service"] = data["service"]
    return out
