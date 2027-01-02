"""Generated from Smithy shape ``com.amazonaws.rds#DisableHttpEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.boolean
    import capo_rds.types.string


class DisableHttpEndpointResponse(TypedDict, closed=True):
    resource_arn: NotRequired["capo_rds.types.string.String"]
    """<p>The ARN of the DB cluster.</p>"""
    http_endpoint_enabled: NotRequired["capo_rds.types.boolean.Boolean"]
    """<p>Indicates whether the HTTP endpoint is enabled or disabled for the DB cluster.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DisableHttpEndpointResponse:
    out: DisableHttpEndpointResponse = {}  # type: ignore[typeddict-item]
    child_resource_arn = el.find("ResourceArn")
    if child_resource_arn is not None:
        out["resource_arn"] = str(child_resource_arn.text or "")
    child_http_endpoint_enabled = el.find("HttpEndpointEnabled")
    if child_http_endpoint_enabled is not None:
        out["http_endpoint_enabled"] = (
            child_http_endpoint_enabled.text or ""
        ).lower() == "true"
    return out
