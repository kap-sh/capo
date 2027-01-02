"""Generated from Smithy shape ``com.amazonaws.securityhub#AvailabilityZone``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AvailabilityZone(TypedDict, closed=True):
    zone_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of the Availability Zone.</p>"""
    subnet_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ID of the subnet. You can specify one subnet per Availability Zone.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AvailabilityZone) -> dict:
    out: dict = {}
    if "zone_name" in value:
        out["ZoneName"] = value["zone_name"]
    if "subnet_id" in value:
        out["SubnetId"] = value["subnet_id"]
    return out


def _deserialize_json(data: dict) -> AvailabilityZone:
    out: AvailabilityZone = {}  # type: ignore[typeddict-item]
    if data.get("ZoneName") is not None:
        out["zone_name"] = data["ZoneName"]
    if data.get("SubnetId") is not None:
        out["subnet_id"] = data["SubnetId"]
    return out
