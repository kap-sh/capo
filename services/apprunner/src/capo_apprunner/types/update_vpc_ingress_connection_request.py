"""Generated from Smithy shape ``com.amazonaws.apprunner#UpdateVpcIngressConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apprunner.types.app_runner_resource_arn
    import capo_apprunner.types.ingress_vpc_configuration


class UpdateVpcIngressConnectionRequest(TypedDict, closed=True):
    vpc_ingress_connection_arn: (
        "capo_apprunner.types.app_runner_resource_arn.AppRunnerResourceArn"
    )
    """<p>The Amazon Resource Name (Arn) for the App Runner VPC Ingress Connection resource that you want to update.</p>"""
    ingress_vpc_configuration: (
        "capo_apprunner.types.ingress_vpc_configuration.IngressVpcConfiguration"
    )
    """<p>Specifications for the customer’s Amazon VPC and the related Amazon Web Services PrivateLink VPC endpoint that are used to update the VPC Ingress Connection resource.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateVpcIngressConnectionRequest) -> dict:
    out: dict = {}
    out["VpcIngressConnectionArn"] = value["vpc_ingress_connection_arn"]
    import capo_apprunner.types.ingress_vpc_configuration

    out["IngressVpcConfiguration"] = (
        capo_apprunner.types.ingress_vpc_configuration._serialize_aws_json_1_0(
            value["ingress_vpc_configuration"]
        )
    )
    return out
