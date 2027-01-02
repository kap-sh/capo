"""Generated from Smithy shape ``com.amazonaws.backupgateway#UpdateGatewaySoftwareNowInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_gateway.types.gateway_arn


class UpdateGatewaySoftwareNowInput(TypedDict, closed=True):
    gateway_arn: "capo_backup_gateway.types.gateway_arn.GatewayArn"
    """<p>The Amazon Resource Name (ARN) of the gateway to be updated.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateGatewaySoftwareNowInput) -> dict:
    out: dict = {}
    out["GatewayArn"] = value["gateway_arn"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateGatewaySoftwareNowInput) -> dict:
    out: dict = {}
    out["GatewayArn"] = value["gateway_arn"]
    return out
