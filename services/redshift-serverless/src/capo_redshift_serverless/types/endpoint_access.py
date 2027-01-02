"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#EndpointAccess``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_redshift_serverless.types.subnet_id_list
    import capo_redshift_serverless.types.vpc_endpoint
    import capo_redshift_serverless.types.vpc_security_group_membership_list


class EndpointAccess(TypedDict, closed=True):
    endpoint_name: NotRequired["str"]
    """<p>The name of the VPC endpoint.</p>"""
    endpoint_status: NotRequired["str"]
    """<p>The status of the VPC endpoint.</p>"""
    workgroup_name: NotRequired["str"]
    """<p>The name of the workgroup associated with the endpoint.</p>"""
    endpoint_create_time: NotRequired["datetime.datetime"]
    """<p>The time that the endpoint was created.</p>"""
    port: NotRequired["int"]
    """<p>The port number on which Amazon Redshift Serverless accepts incoming connections.</p>"""
    address: NotRequired["str"]
    """<p>The DNS address of the endpoint.</p>"""
    subnet_ids: NotRequired[
        "capo_redshift_serverless.types.subnet_id_list.SubnetIdList"
    ]
    """<p>The unique identifier of subnets where Amazon Redshift Serverless choose to deploy the VPC endpoint.</p>"""
    vpc_security_groups: NotRequired[
        "capo_redshift_serverless.types.vpc_security_group_membership_list.VpcSecurityGroupMembershipList"
    ]
    """<p>The security groups associated with the endpoint.</p>"""
    vpc_endpoint: NotRequired["capo_redshift_serverless.types.vpc_endpoint.VpcEndpoint"]
    """<p>The connection endpoint for connecting to Amazon Redshift Serverless.</p>"""
    endpoint_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the VPC endpoint.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EndpointAccess:
    out: EndpointAccess = {}  # type: ignore[typeddict-item]
    if data.get("endpointName") is not None:
        out["endpoint_name"] = data["endpointName"]
    if data.get("endpointStatus") is not None:
        out["endpoint_status"] = data["endpointStatus"]
    if data.get("workgroupName") is not None:
        out["workgroup_name"] = data["workgroupName"]
    if data.get("endpointCreateTime") is not None:
        import datetime

        out["endpoint_create_time"] = datetime.datetime.fromisoformat(
            data["endpointCreateTime"].replace("Z", "+00:00")
        )
    if data.get("port") is not None:
        out["port"] = data["port"]
    if data.get("address") is not None:
        out["address"] = data["address"]
    if data.get("subnetIds") is not None:
        import capo_redshift_serverless.types.subnet_id_list

        out["subnet_ids"] = (
            capo_redshift_serverless.types.subnet_id_list._deserialize_aws_json_1_1(
                data["subnetIds"]
            )
        )
    if data.get("vpcSecurityGroups") is not None:
        import capo_redshift_serverless.types.vpc_security_group_membership_list

        out["vpc_security_groups"] = (
            capo_redshift_serverless.types.vpc_security_group_membership_list._deserialize_aws_json_1_1(
                data["vpcSecurityGroups"]
            )
        )
    if data.get("vpcEndpoint") is not None:
        import capo_redshift_serverless.types.vpc_endpoint

        out["vpc_endpoint"] = (
            capo_redshift_serverless.types.vpc_endpoint._deserialize_aws_json_1_1(
                data["vpcEndpoint"]
            )
        )
    if data.get("endpointArn") is not None:
        out["endpoint_arn"] = data["endpointArn"]
    return out
