"""Generated from Smithy shape ``com.amazonaws.apprunner#VpcIngressConnectionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apprunner.types.app_runner_resource_arn


class VpcIngressConnectionSummary(TypedDict, closed=True):
    vpc_ingress_connection_arn: NotRequired[
        "capo_apprunner.types.app_runner_resource_arn.AppRunnerResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the VPC Ingress Connection. </p>"""
    service_arn: NotRequired[
        "capo_apprunner.types.app_runner_resource_arn.AppRunnerResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the service associated with the VPC Ingress Connection. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> VpcIngressConnectionSummary:
    out: VpcIngressConnectionSummary = {}  # type: ignore[typeddict-item]
    if data.get("VpcIngressConnectionArn") is not None:
        out["vpc_ingress_connection_arn"] = data["VpcIngressConnectionArn"]
    if data.get("ServiceArn") is not None:
        out["service_arn"] = data["ServiceArn"]
    return out
