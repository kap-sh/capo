"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsCodeBuildProjectVpcConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.non_empty_string_list


class AwsCodeBuildProjectVpcConfig(TypedDict, closed=True):
    vpc_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ID of the VPC.</p>"""
    subnets: NotRequired[
        "capo_securityhub.types.non_empty_string_list.NonEmptyStringList"
    ]
    """<p>A list of one or more subnet IDs in your VPC.</p>"""
    security_group_ids: NotRequired[
        "capo_securityhub.types.non_empty_string_list.NonEmptyStringList"
    ]
    """<p>A list of one or more security group IDs in your VPC.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsCodeBuildProjectVpcConfig) -> dict:
    out: dict = {}
    if "vpc_id" in value:
        out["VpcId"] = value["vpc_id"]
    if "subnets" in value:
        import capo_securityhub.types.non_empty_string_list

        out["Subnets"] = capo_securityhub.types.non_empty_string_list._serialize_json(
            value["subnets"]
        )
    if "security_group_ids" in value:
        import capo_securityhub.types.non_empty_string_list

        out["SecurityGroupIds"] = (
            capo_securityhub.types.non_empty_string_list._serialize_json(
                value["security_group_ids"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AwsCodeBuildProjectVpcConfig:
    out: AwsCodeBuildProjectVpcConfig = {}  # type: ignore[typeddict-item]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    if data.get("Subnets") is not None:
        import capo_securityhub.types.non_empty_string_list

        out["subnets"] = capo_securityhub.types.non_empty_string_list._deserialize_json(
            data["Subnets"]
        )
    if data.get("SecurityGroupIds") is not None:
        import capo_securityhub.types.non_empty_string_list

        out["security_group_ids"] = (
            capo_securityhub.types.non_empty_string_list._deserialize_json(
                data["SecurityGroupIds"]
            )
        )
    return out
