"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#DeleteIntegrationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string


class DeleteIntegrationRequest(TypedDict, closed=True):
    api_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The API identifier.</p>"""
    integration_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The integration ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteIntegrationRequest) -> dict:
    out: dict = {}
    return out
