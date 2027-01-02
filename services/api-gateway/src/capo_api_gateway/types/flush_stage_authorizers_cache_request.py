"""Generated from Smithy shape ``com.amazonaws.apigateway#FlushStageAuthorizersCacheRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.string


class FlushStageAuthorizersCacheRequest(TypedDict, closed=True):
    rest_api_id: "capo_api_gateway.types.string.String"
    """<p>The string identifier of the associated RestApi.</p>"""
    stage_name: "capo_api_gateway.types.string.String"
    """<p>The name of the stage to flush.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FlushStageAuthorizersCacheRequest) -> dict:
    out: dict = {}
    return out
