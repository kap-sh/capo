"""Generated from Smithy shape ``com.amazonaws.lightsail#AvailabilityZone``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.non_empty_string


class AvailabilityZone(TypedDict, closed=True):
    zone_name: NotRequired["capo_lightsail.types.non_empty_string.NonEmptyString"]
    """<p>The name of the Availability Zone. The format is <code>us-east-2a</code> (case-sensitive).</p>"""
    state: NotRequired["capo_lightsail.types.non_empty_string.NonEmptyString"]
    """<p>The state of the Availability Zone.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AvailabilityZone:
    out: AvailabilityZone = {}  # type: ignore[typeddict-item]
    if data.get("zoneName") is not None:
        out["zone_name"] = data["zoneName"]
    if data.get("state") is not None:
        out["state"] = data["state"]
    return out
