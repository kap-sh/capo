"""Generated from Smithy shape ``com.amazonaws.apprunner#IngressVpcConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apprunner.types.string


class IngressVpcConfiguration(TypedDict, closed=True):
    vpc_id: NotRequired["capo_apprunner.types.string.String"]
    """<p>The ID of the VPC that is used for the VPC endpoint.</p>"""
    vpc_endpoint_id: NotRequired["capo_apprunner.types.string.String"]
    """<p>The ID of the VPC endpoint that your App Runner service connects to. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: IngressVpcConfiguration) -> dict:
    out: dict = {}
    if "vpc_id" in value:
        out["VpcId"] = value["vpc_id"]
    if "vpc_endpoint_id" in value:
        out["VpcEndpointId"] = value["vpc_endpoint_id"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> IngressVpcConfiguration:
    out: IngressVpcConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    if data.get("VpcEndpointId") is not None:
        out["vpc_endpoint_id"] = data["VpcEndpointId"]
    return out
