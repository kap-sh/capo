"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#NetworkConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mwaa_serverless.types.security_group_ids
    import capo_mwaa_serverless.types.subnet_ids


class NetworkConfiguration(TypedDict, closed=True):
    security_group_ids: NotRequired[
        "capo_mwaa_serverless.types.security_group_ids.SecurityGroupIds"
    ]
    """<p>A list of VPC security group IDs to associate with the workflow execution environment.</p>"""
    subnet_ids: NotRequired["capo_mwaa_serverless.types.subnet_ids.SubnetIds"]
    """<p>A list of VPC subnet IDs where the workflow execution environment is deployed.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: NetworkConfiguration) -> dict:
    out: dict = {}
    if "security_group_ids" in value:
        import capo_mwaa_serverless.types.security_group_ids

        out["SecurityGroupIds"] = (
            capo_mwaa_serverless.types.security_group_ids._serialize_aws_json_1_0(
                value["security_group_ids"]
            )
        )
    if "subnet_ids" in value:
        import capo_mwaa_serverless.types.subnet_ids

        out["SubnetIds"] = (
            capo_mwaa_serverless.types.subnet_ids._serialize_aws_json_1_0(
                value["subnet_ids"]
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> NetworkConfiguration:
    out: NetworkConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("SecurityGroupIds") is not None:
        import capo_mwaa_serverless.types.security_group_ids

        out["security_group_ids"] = (
            capo_mwaa_serverless.types.security_group_ids._deserialize_aws_json_1_0(
                data["SecurityGroupIds"]
            )
        )
    if data.get("SubnetIds") is not None:
        import capo_mwaa_serverless.types.subnet_ids

        out["subnet_ids"] = (
            capo_mwaa_serverless.types.subnet_ids._deserialize_aws_json_1_0(
                data["SubnetIds"]
            )
        )
    return out
