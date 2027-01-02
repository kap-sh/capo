"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEksClusterResourcesVpcConfigDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.boolean
    import capo_securityhub.types.non_empty_string_list


class AwsEksClusterResourcesVpcConfigDetails(TypedDict, closed=True):
    security_group_ids: NotRequired[
        "capo_securityhub.types.non_empty_string_list.NonEmptyStringList"
    ]
    """<p>The security groups that are associated with the cross-account elastic network interfaces that are used to allow communication between your nodes and the Amazon EKS control plane.</p>"""
    subnet_ids: NotRequired[
        "capo_securityhub.types.non_empty_string_list.NonEmptyStringList"
    ]
    """<p>The subnets that are associated with the cluster.</p>"""
    endpoint_public_access: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p> Indicates whether the Amazon EKS public API server endpoint is turned on. If the Amazon EKS public API server endpoint is turned off, your cluster's Kubernetes API server can only receive requests that originate from within the cluster VPC. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEksClusterResourcesVpcConfigDetails) -> dict:
    out: dict = {}
    if "security_group_ids" in value:
        import capo_securityhub.types.non_empty_string_list

        out["SecurityGroupIds"] = (
            capo_securityhub.types.non_empty_string_list._serialize_json(
                value["security_group_ids"]
            )
        )
    if "subnet_ids" in value:
        import capo_securityhub.types.non_empty_string_list

        out["SubnetIds"] = capo_securityhub.types.non_empty_string_list._serialize_json(
            value["subnet_ids"]
        )
    if "endpoint_public_access" in value:
        out["EndpointPublicAccess"] = value["endpoint_public_access"]
    return out


def _deserialize_json(data: dict) -> AwsEksClusterResourcesVpcConfigDetails:
    out: AwsEksClusterResourcesVpcConfigDetails = {}  # type: ignore[typeddict-item]
    if data.get("SecurityGroupIds") is not None:
        import capo_securityhub.types.non_empty_string_list

        out["security_group_ids"] = (
            capo_securityhub.types.non_empty_string_list._deserialize_json(
                data["SecurityGroupIds"]
            )
        )
    if data.get("SubnetIds") is not None:
        import capo_securityhub.types.non_empty_string_list

        out["subnet_ids"] = (
            capo_securityhub.types.non_empty_string_list._deserialize_json(
                data["SubnetIds"]
            )
        )
    if data.get("EndpointPublicAccess") is not None:
        out["endpoint_public_access"] = data["EndpointPublicAccess"]
    return out
