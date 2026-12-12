"""Generated from Smithy shape ``com.amazonaws.storagegateway#UpdateGatewaySoftwareNowOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.gateway_arn
    import capo_storage_gateway.types.target_software_version


class UpdateGatewaySoftwareNowOutput(TypedDict, closed=True):
    gateway_arn: NotRequired["capo_storage_gateway.types.gateway_arn.GatewayARN"]
    target_software_version: NotRequired[
        "capo_storage_gateway.types.target_software_version.TargetSoftwareVersion"
    ]
    """<p>The available software version that you want to update the gateway to.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateGatewaySoftwareNowOutput) -> dict:
    out: dict = {}
    if "gateway_arn" in value:
        out["GatewayARN"] = value["gateway_arn"]
    if "target_software_version" in value:
        out["TargetSoftwareVersion"] = value["target_software_version"]
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateGatewaySoftwareNowOutput:
    out: UpdateGatewaySoftwareNowOutput = {}  # type: ignore[typeddict-item]
    if data.get("GatewayARN") is not None:
        out["gateway_arn"] = data["GatewayARN"]
    if data.get("TargetSoftwareVersion") is not None:
        out["target_software_version"] = data["TargetSoftwareVersion"]
    return out
