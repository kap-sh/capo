"""Generated from Smithy shape ``com.amazonaws.apigateway#CreateUsagePlanKeyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.string


class CreateUsagePlanKeyRequest(TypedDict, closed=True):
    usage_plan_id: "capo_api_gateway.types.string.String"
    """<p>The Id of the UsagePlan resource representing the usage plan containing the to-be-created UsagePlanKey resource representing a plan customer.</p>"""
    key_id: "capo_api_gateway.types.string.String"
    """<p>The identifier of a UsagePlanKey resource for a plan customer.</p>"""
    key_type: "capo_api_gateway.types.string.String"
    """<p>The type of a UsagePlanKey resource for a plan customer.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateUsagePlanKeyRequest) -> dict:
    out: dict = {}
    out["keyId"] = value["key_id"]
    out["keyType"] = value["key_type"]
    return out
