"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AggregatableField``."""

from typing import Literal, TypeAlias, cast

"""<p>The fields that you can group customer accounts by in <code>GetCustomerAccountStatistics</code>.</p>"""
AggregatableField: TypeAlias = Literal[
    "ENRICHMENT_STATUS",
    "AWS_INDUSTRY",
    "SEGMENT",
    "REGION",
    "SOLUTION_CATEGORY",
    "ACCOUNT_PLANNING_QUALIFICATION",
    "PROGRAM_ELIGIBILITY",
    "MARKETPLACE_ENGAGEMENT_SCORE",
    "GEO",
    "COUNTRY",
    "SOLUTION_SCORE",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AggregatableField) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> AggregatableField:
    return cast(AggregatableField, data)
