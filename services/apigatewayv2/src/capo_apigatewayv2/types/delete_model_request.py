"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#DeleteModelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string


class DeleteModelRequest(TypedDict, closed=True):
    api_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The API identifier.</p>"""
    model_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The model ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteModelRequest) -> dict:
    out: dict = {}
    return out
