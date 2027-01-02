"""Generated from Smithy shape ``com.amazonaws.workmail#DescribeEmailMonitoringConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.log_group_arn
    import capo_workmail.types.role_arn


class DescribeEmailMonitoringConfigurationResponse(TypedDict, closed=True):
    role_arn: NotRequired["capo_workmail.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM Role associated with the email monitoring configuration.</p>"""
    log_group_arn: NotRequired["capo_workmail.types.log_group_arn.LogGroupArn"]
    """<p>The Amazon Resource Name (ARN) of the CloudWatch Log group associated with the email monitoring configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeEmailMonitoringConfigurationResponse:
    out: DescribeEmailMonitoringConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("LogGroupArn") is not None:
        out["log_group_arn"] = data["LogGroupArn"]
    return out
