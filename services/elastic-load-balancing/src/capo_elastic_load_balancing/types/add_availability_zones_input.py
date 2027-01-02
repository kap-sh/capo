"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#AddAvailabilityZonesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.access_point_name
    import capo_elastic_load_balancing.types.availability_zones


class AddAvailabilityZonesInput(TypedDict, closed=True):
    load_balancer_name: (
        "capo_elastic_load_balancing.types.access_point_name.AccessPointName"
    )
    """<p>The name of the load balancer.</p>"""
    availability_zones: (
        "capo_elastic_load_balancing.types.availability_zones.AvailabilityZones"
    )
    """<p>The Availability Zones. These must be in the same region as the load balancer.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: AddAvailabilityZonesInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}LoadBalancerName", str(value["load_balancer_name"])))
    import capo_elastic_load_balancing.types.availability_zones

    capo_elastic_load_balancing.types.availability_zones._serialize_query(
        value["availability_zones"], pairs, f"{key_prefix}AvailabilityZones"
    )
