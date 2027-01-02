"""Generated from Smithy shape ``com.amazonaws.apigateway#DeleteIntegrationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.string


class DeleteIntegrationRequest(TypedDict, closed=True):
    rest_api_id: "capo_api_gateway.types.string.String"
    """<p>The string identifier of the associated RestApi.</p>"""
    resource_id: "capo_api_gateway.types.string.String"
    """<p>Specifies a delete integration request's resource identifier.</p>"""
    http_method: "capo_api_gateway.types.string.String"
    """<p>Specifies a delete integration request's HTTP method.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteIntegrationRequest) -> dict:
    out: dict = {}
    return out
