"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#AvailabilityZones``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.availability_zone

AvailabilityZones: TypeAlias = list[
    "capo_elastic_load_balancing_v2.types.availability_zone.AvailabilityZone"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AvailabilityZones:
    import capo_elastic_load_balancing_v2.types.availability_zone

    out: AvailabilityZones = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_load_balancing_v2.types.availability_zone._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> AvailabilityZones:
    import capo_elastic_load_balancing_v2.types.availability_zone

    out: AvailabilityZones = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_load_balancing_v2.types.availability_zone._deserialize_query(
                child
            )
        )
    return out
