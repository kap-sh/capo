"""Generated from Smithy shape ``com.amazonaws.ec2#FailoverAvailabilityZone``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.supplementary_availability_zone_id
    import capo_ec2.types.supplementary_availability_zone_name


class FailoverAvailabilityZone(TypedDict, closed=True):
    availability_zone: NotRequired[
        "capo_ec2.types.supplementary_availability_zone_name.SupplementaryAvailabilityZoneName"
    ]
    """<p>The name of the Availability Zone.</p>"""
    availability_zone_id: NotRequired[
        "capo_ec2.types.supplementary_availability_zone_id.SupplementaryAvailabilityZoneId"
    ]
    """<p>The ID of the Availability Zone.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> FailoverAvailabilityZone:
    out: FailoverAvailabilityZone = {}  # type: ignore[typeddict-item]
    child_availability_zone = el.find("availabilityZone")
    if child_availability_zone is not None:
        out["availability_zone"] = str(child_availability_zone.text or "")
    child_availability_zone_id = el.find("availabilityZoneId")
    if child_availability_zone_id is not None:
        out["availability_zone_id"] = str(child_availability_zone_id.text or "")
    return out
