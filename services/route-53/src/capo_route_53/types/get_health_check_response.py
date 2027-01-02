"""Generated from Smithy shape ``com.amazonaws.route53#GetHealthCheckResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element
from capo_route_53.errors import DeserializationError

if TYPE_CHECKING:
    import capo_route_53.types.health_check


class GetHealthCheckResponse(TypedDict, closed=True):
    health_check: "capo_route_53.types.health_check.HealthCheck"
    """<p>A complex type that contains information about one health check that is associated with the current Amazon Web Services account.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetHealthCheckResponse:
    out: GetHealthCheckResponse = {}  # type: ignore[typeddict-item]
    child_health_check = el.find("HealthCheck")
    if child_health_check is not None:
        import capo_route_53.types.health_check

        out["health_check"] = capo_route_53.types.health_check._deserialize_xml(
            child_health_check
        )
    else:
        raise DeserializationError("GetHealthCheckResponse.health_check required")
    return out
