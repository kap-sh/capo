"""Generated from Smithy shape ``com.amazonaws.apprunner#VpcIngressConnection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apprunner.types.app_runner_resource_arn
    import capo_apprunner.types.customer_account_id
    import capo_apprunner.types.domain_name
    import capo_apprunner.types.ingress_vpc_configuration
    import capo_apprunner.types.timestamp
    import capo_apprunner.types.vpc_ingress_connection_name
    import capo_apprunner.types.vpc_ingress_connection_status


class VpcIngressConnection(TypedDict, closed=True):
    vpc_ingress_connection_arn: NotRequired[
        "capo_apprunner.types.app_runner_resource_arn.AppRunnerResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the VPC Ingress Connection. </p>"""
    vpc_ingress_connection_name: NotRequired[
        "capo_apprunner.types.vpc_ingress_connection_name.VpcIngressConnectionName"
    ]
    """<p>The customer-provided VPC Ingress Connection name.</p>"""
    service_arn: NotRequired[
        "capo_apprunner.types.app_runner_resource_arn.AppRunnerResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the service associated with the VPC Ingress Connection. </p>"""
    status: NotRequired[
        "capo_apprunner.types.vpc_ingress_connection_status.VpcIngressConnectionStatus"
    ]
    """<p>The current status of the VPC Ingress Connection. The VPC Ingress Connection displays one of the following statuses: <code>AVAILABLE</code>, <code>PENDING_CREATION</code>, <code>PENDING_UPDATE</code>, <code>PENDING_DELETION</code>,<code>FAILED_CREATION</code>, <code>FAILED_UPDATE</code>, <code>FAILED_DELETION</code>, and <code>DELETED</code>.. </p>"""
    account_id: NotRequired[
        "capo_apprunner.types.customer_account_id.CustomerAccountId"
    ]
    """<p>The Account Id you use to create the VPC Ingress Connection resource.</p>"""
    domain_name: NotRequired["capo_apprunner.types.domain_name.DomainName"]
    """<p>The domain name associated with the VPC Ingress Connection resource.</p>"""
    ingress_vpc_configuration: NotRequired[
        "capo_apprunner.types.ingress_vpc_configuration.IngressVpcConfiguration"
    ]
    """<p>Specifications for the customer’s VPC and related PrivateLink VPC endpoint that are used to associate with the VPC Ingress Connection resource.</p>"""
    created_at: NotRequired["capo_apprunner.types.timestamp.Timestamp"]
    """<p>The time when the VPC Ingress Connection was created. It's in the Unix time stamp format.</p> <ul> <li> <p> Type: Timestamp </p> </li> <li> <p> Required: Yes </p> </li> </ul>"""
    deleted_at: NotRequired["capo_apprunner.types.timestamp.Timestamp"]
    """<p>The time when the App Runner service was deleted. It's in the Unix time stamp format.</p> <ul> <li> <p> Type: Timestamp </p> </li> <li> <p> Required: No </p> </li> </ul>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> VpcIngressConnection:
    out: VpcIngressConnection = {}  # type: ignore[typeddict-item]
    if data.get("VpcIngressConnectionArn") is not None:
        out["vpc_ingress_connection_arn"] = data["VpcIngressConnectionArn"]
    if data.get("VpcIngressConnectionName") is not None:
        out["vpc_ingress_connection_name"] = data["VpcIngressConnectionName"]
    if data.get("ServiceArn") is not None:
        out["service_arn"] = data["ServiceArn"]
    if data.get("Status") is not None:
        import capo_apprunner.types.vpc_ingress_connection_status

        out["status"] = (
            capo_apprunner.types.vpc_ingress_connection_status._deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("IngressVpcConfiguration") is not None:
        import capo_apprunner.types.ingress_vpc_configuration

        out["ingress_vpc_configuration"] = (
            capo_apprunner.types.ingress_vpc_configuration._deserialize_aws_json_1_0(
                data["IngressVpcConfiguration"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_apprunner.types.timestamp

        out["created_at"] = capo_apprunner.types.timestamp._deserialize_aws_json_1_0(
            data["CreatedAt"]
        )
    if data.get("DeletedAt") is not None:
        import capo_apprunner.types.timestamp

        out["deleted_at"] = capo_apprunner.types.timestamp._deserialize_aws_json_1_0(
            data["DeletedAt"]
        )
    return out
