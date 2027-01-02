"""Generated from Smithy shape ``com.amazonaws.configservice#ConfigRuleComplianceSummaryGroupKey``."""

from typing import Literal, TypeAlias

ConfigRuleComplianceSummaryGroupKey: TypeAlias = Literal[
    "ACCOUNT_ID",
    "AWS_REGION",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConfigRuleComplianceSummaryGroupKey) -> str:
    return value
