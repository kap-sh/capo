"""Generated from Smithy shape ``com.amazonaws.route53#GetHealthCheckSourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element
from capo_route_53.errors import DeserializationError

if TYPE_CHECKING:
    import capo_route_53.types.health_check_source


class GetHealthCheckSourceResponse(TypedDict, closed=True):
    health_check_source: "capo_route_53.types.health_check_source.HealthCheckSource"
    """<p>A complex type that contains information about the specified health check source.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetHealthCheckSourceResponse:
    out: GetHealthCheckSourceResponse = {}  # type: ignore[typeddict-item]
    child_health_check_source = el.find("HealthCheckSource")
    if child_health_check_source is not None:
        import capo_route_53.types.health_check_source

        out["health_check_source"] = (
            capo_route_53.types.health_check_source._deserialize_xml(
                child_health_check_source
            )
        )
    else:
        raise DeserializationError(
            "GetHealthCheckSourceResponse.health_check_source required"
        )
    return out
