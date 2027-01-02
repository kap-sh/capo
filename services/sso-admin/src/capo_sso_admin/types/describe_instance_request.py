"""Generated from Smithy shape ``com.amazonaws.ssoadmin#DescribeInstanceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.instance_arn


class DescribeInstanceRequest(TypedDict, closed=True):
    instance_arn: "capo_sso_admin.types.instance_arn.InstanceArn"
    """<p>The ARN of the instance of IAM Identity Center under which the operation will run.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeInstanceRequest) -> dict:
    out: dict = {}
    out["InstanceArn"] = value["instance_arn"]
    return out
