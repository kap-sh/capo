"""Generated from Smithy shape ``com.amazonaws.guardduty#VpcConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.security_groups
    import capo_guardduty.types.string
    import capo_guardduty.types.subnet_ids


class VpcConfig(TypedDict, closed=True):
    subnet_ids: NotRequired["capo_guardduty.types.subnet_ids.SubnetIds"]
    """<p>The identifiers of the subnets that are associated with your Lambda function.</p>"""
    vpc_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The identifier of the Amazon Virtual Private Cloud.</p>"""
    security_groups: NotRequired["capo_guardduty.types.security_groups.SecurityGroups"]
    """<p>The identifier of the security group attached to the Lambda function.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VpcConfig:
    out: VpcConfig = {}  # type: ignore[typeddict-item]
    if data.get("subnetIds") is not None:
        import capo_guardduty.types.subnet_ids

        out["subnet_ids"] = capo_guardduty.types.subnet_ids._deserialize_json(
            data["subnetIds"]
        )
    if data.get("vpcId") is not None:
        out["vpc_id"] = data["vpcId"]
    if data.get("securityGroups") is not None:
        import capo_guardduty.types.security_groups

        out["security_groups"] = capo_guardduty.types.security_groups._deserialize_json(
            data["securityGroups"]
        )
    return out
