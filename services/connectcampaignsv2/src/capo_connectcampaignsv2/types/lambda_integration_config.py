"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#LambdaIntegrationConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.lambda_arn


class LambdaIntegrationConfig(TypedDict, closed=True):
    function_arn: "capo_connectcampaignsv2.types.lambda_arn.LambdaArn"


# --- restJson1 ser/de ---
def _serialize_json(value: LambdaIntegrationConfig) -> dict:
    out: dict = {}
    out["functionArn"] = value["function_arn"]
    return out
