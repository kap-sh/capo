"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#RemoveAvailabilityZonesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.availability_zones


class RemoveAvailabilityZonesOutput(TypedDict, closed=True):
    availability_zones: NotRequired[
        "capo_elastic_load_balancing.types.availability_zones.AvailabilityZones"
    ]
    """<p>The remaining Availability Zones for the load balancer.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RemoveAvailabilityZonesOutput:
    out: RemoveAvailabilityZonesOutput = {}  # type: ignore[typeddict-item]
    child_availability_zones = el.find("AvailabilityZones")
    if child_availability_zones is not None:
        import capo_elastic_load_balancing.types.availability_zones

        out["availability_zones"] = (
            capo_elastic_load_balancing.types.availability_zones._deserialize_query(
                child_availability_zones
            )
        )
    return out
