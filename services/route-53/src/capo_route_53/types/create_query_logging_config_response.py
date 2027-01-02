"""Generated from Smithy shape ``com.amazonaws.route53#CreateQueryLoggingConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element
from capo_route_53.errors import DeserializationError

if TYPE_CHECKING:
    import capo_route_53.types.query_logging_config
    import capo_route_53.types.resource_uri


class CreateQueryLoggingConfigResponse(TypedDict, closed=True):
    query_logging_config: "capo_route_53.types.query_logging_config.QueryLoggingConfig"
    """<p>A complex type that contains the ID for a query logging configuration, the ID of the hosted zone that you want to log queries for, and the ARN for the log group that you want Amazon Route 53 to send query logs to.</p>"""
    location: "capo_route_53.types.resource_uri.ResourceURI"
    """<p>The unique URL representing the new query logging configuration.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CreateQueryLoggingConfigResponse:
    out: CreateQueryLoggingConfigResponse = {}  # type: ignore[typeddict-item]
    child_query_logging_config = el.find("QueryLoggingConfig")
    if child_query_logging_config is not None:
        import capo_route_53.types.query_logging_config

        out["query_logging_config"] = (
            capo_route_53.types.query_logging_config._deserialize_xml(
                child_query_logging_config
            )
        )
    else:
        raise DeserializationError(
            "CreateQueryLoggingConfigResponse.query_logging_config required"
        )
    return out
