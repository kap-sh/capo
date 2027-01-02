"""Generated from Smithy shape ``com.amazonaws.apprunner#VpcDNSTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apprunner.types.app_runner_resource_arn
    import capo_apprunner.types.domain_name
    import capo_apprunner.types.string


class VpcDNSTarget(TypedDict, closed=True):
    vpc_ingress_connection_arn: NotRequired[
        "capo_apprunner.types.app_runner_resource_arn.AppRunnerResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the VPC Ingress Connection that is associated with your service.</p>"""
    vpc_id: NotRequired["capo_apprunner.types.string.String"]
    """<p>The ID of the Amazon VPC that is associated with the custom domain name of the target DNS.</p>"""
    domain_name: NotRequired["capo_apprunner.types.domain_name.DomainName"]
    """<p>The domain name of your target DNS that is associated with the Amazon VPC.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> VpcDNSTarget:
    out: VpcDNSTarget = {}  # type: ignore[typeddict-item]
    if data.get("VpcIngressConnectionArn") is not None:
        out["vpc_ingress_connection_arn"] = data["VpcIngressConnectionArn"]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    return out
