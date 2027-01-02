"""Generated from Smithy shape ``com.amazonaws.backupgateway#DisassociateGatewayFromServerInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_gateway.types.gateway_arn


class DisassociateGatewayFromServerInput(TypedDict, closed=True):
    gateway_arn: "capo_backup_gateway.types.gateway_arn.GatewayArn"
    """<p>The Amazon Resource Name (ARN) of the gateway to disassociate.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DisassociateGatewayFromServerInput) -> dict:
    out: dict = {}
    out["GatewayArn"] = value["gateway_arn"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DisassociateGatewayFromServerInput) -> dict:
    out: dict = {}
    out["GatewayArn"] = value["gateway_arn"]
    return out
