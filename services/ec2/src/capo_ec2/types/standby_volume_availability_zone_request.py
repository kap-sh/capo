"""Generated from Smithy shape ``com.amazonaws.ec2#StandbyVolumeAvailabilityZoneRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.supplementary_availability_zone_id
    import capo_ec2.types.supplementary_availability_zone_name


class StandbyVolumeAvailabilityZoneRequest(TypedDict, closed=True):
    availability_zone: NotRequired[
        "capo_ec2.types.supplementary_availability_zone_name.SupplementaryAvailabilityZoneName"
    ]
    """<p>The name of the standby Availability Zone. For example, <code>us-east-1a</code>.</p> <p>Either <code>AvailabilityZone</code> or <code>AvailabilityZoneId</code> must be specified, but not both.</p>"""
    availability_zone_id: NotRequired[
        "capo_ec2.types.supplementary_availability_zone_id.SupplementaryAvailabilityZoneId"
    ]
    """<p>The ID of the standby Availability Zone. For example, <code>use1-az1</code>.</p> <p>Either <code>AvailabilityZone</code> or <code>AvailabilityZoneId</code> must be specified, but not both.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: StandbyVolumeAvailabilityZoneRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "availability_zone" in value:
        pairs.append((f"{key_prefix}AvailabilityZone", str(value["availability_zone"])))
    if "availability_zone_id" in value:
        pairs.append(
            (f"{key_prefix}AvailabilityZoneId", str(value["availability_zone_id"]))
        )


def deserialize_ec2_query(el: Element) -> StandbyVolumeAvailabilityZoneRequest:
    out: StandbyVolumeAvailabilityZoneRequest = {}  # type: ignore[typeddict-item]
    child_availability_zone = el.find("AvailabilityZone")
    if child_availability_zone is not None:
        out["availability_zone"] = str(child_availability_zone.text or "")
    child_availability_zone_id = el.find("AvailabilityZoneId")
    if child_availability_zone_id is not None:
        out["availability_zone_id"] = str(child_availability_zone_id.text or "")
    return out
