"""Generated from Smithy shape ``com.amazonaws.ec2#FailoverAvailabilityZoneList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.failover_availability_zone

FailoverAvailabilityZoneList: TypeAlias = list[
    "capo_ec2.types.failover_availability_zone.FailoverAvailabilityZone"
]


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: FailoverAvailabilityZoneList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.failover_availability_zone

        capo_ec2.types.failover_availability_zone.serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )


def deserialize_ec2_query(el: Element) -> FailoverAvailabilityZoneList:
    import capo_ec2.types.failover_availability_zone

    out: FailoverAvailabilityZoneList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.failover_availability_zone.deserialize_ec2_query(child)
        )
    return out


def deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> FailoverAvailabilityZoneList:
    import capo_ec2.types.failover_availability_zone

    out: FailoverAvailabilityZoneList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.failover_availability_zone.deserialize_ec2_query(child)
        )
    return out
