"""Generated from Smithy shape ``com.amazonaws.route53#GetHealthCheckLastFailureReasonResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.health_check_observations


class GetHealthCheckLastFailureReasonResponse(TypedDict, closed=True):
    health_check_observations: (
        "capo_route_53.types.health_check_observations.HealthCheckObservations"
    )
    """<p>A list that contains one <code>Observation</code> element for each Amazon Route 53 health checker that is reporting a last failure reason. </p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetHealthCheckLastFailureReasonResponse:
    out: GetHealthCheckLastFailureReasonResponse = {}  # type: ignore[typeddict-item]
    child_health_check_observations = el.find("HealthCheckObservations")
    if child_health_check_observations is not None:
        import capo_route_53.types.health_check_observations

        out["health_check_observations"] = (
            capo_route_53.types.health_check_observations._deserialize_xml(
                child_health_check_observations
            )
        )
    else:
        out["health_check_observations"] = []
    return out
