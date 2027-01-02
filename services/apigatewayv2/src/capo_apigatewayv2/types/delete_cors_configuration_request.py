"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#DeleteCorsConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string


class DeleteCorsConfigurationRequest(TypedDict, closed=True):
    api_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The API identifier.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteCorsConfigurationRequest) -> dict:
    out: dict = {}
    return out
