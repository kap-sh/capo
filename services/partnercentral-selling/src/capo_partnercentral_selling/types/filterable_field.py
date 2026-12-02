"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#FilterableField``."""

from typing import Literal, TypeAlias, cast

"""<p>The fields that you can filter customer accounts on.</p>"""
FilterableField: TypeAlias = Literal[
    "ENRICHMENT_STATUS",
    "COMPANY_NAME",
    "AWS_INDUSTRY",
    "ACCOUNT_PLANNING_QUALIFICATION",
    "PROGRAM_ELIGIBILITY",
    "IMPORT_ID",
    "CREATED_DATE",
    "LAST_MODIFIED_DATE",
    "GEO",
    "COUNTRY",
    "SEGMENT",
    "SOLUTION_CATEGORY",
    "MARKETPLACE_ENGAGEMENT_SCORE",
    "SOLUTION_SCORE",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: FilterableField) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> FilterableField:
    return cast(FilterableField, data)
