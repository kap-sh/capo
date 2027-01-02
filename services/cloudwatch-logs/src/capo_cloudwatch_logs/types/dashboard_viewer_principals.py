"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DashboardViewerPrincipals``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.arn

DashboardViewerPrincipals: TypeAlias = list["capo_cloudwatch_logs.types.arn.Arn"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DashboardViewerPrincipals) -> list:
    return list(value)
