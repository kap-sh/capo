"""Generated from Smithy shape ``com.amazonaws.apiportal#GetApiInventoryItemRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.host
    import capo_apiportal.types.http_method
    import capo_apiportal.types.path
    import capo_apiportal.types.resource_arn


class GetApiInventoryItemRequest(TypedDict, closed=True):
    method: "capo_apiportal.types.http_method.HttpMethod"
    """The HTTP method of the API."""
    host: "capo_apiportal.types.host.Host"
    port: "int"
    """The port the API listens on, from 0 to 65535."""
    path: "capo_apiportal.types.path.Path"
    """The request path of the API."""
    resource_arn: "capo_apiportal.types.resource_arn.ResourceArn"
    """The ARN of the resource that serves the API, such as an API Gateway stage or a load balancer."""


# --- restJson1 ser/de ---
def serialize_json(value: GetApiInventoryItemRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetApiInventoryItemRequest:
    out: GetApiInventoryItemRequest = {}  # type: ignore[typeddict-item]
    return out
