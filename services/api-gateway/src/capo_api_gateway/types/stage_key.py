"""Generated from Smithy shape ``com.amazonaws.apigateway#StageKey``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.string


class StageKey(TypedDict, closed=True):
    rest_api_id: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The string identifier of the associated RestApi.</p>"""
    stage_name: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The stage name associated with the stage key.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StageKey) -> dict:
    out: dict = {}
    if "rest_api_id" in value:
        out["restApiId"] = value["rest_api_id"]
    if "stage_name" in value:
        out["stageName"] = value["stage_name"]
    return out
