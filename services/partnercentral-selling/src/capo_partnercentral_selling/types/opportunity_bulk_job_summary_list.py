"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunityBulkJobSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.opportunity_bulk_job_summary

OpportunityBulkJobSummaryList: TypeAlias = list[
    "capo_partnercentral_selling.types.opportunity_bulk_job_summary.OpportunityBulkJobSummary"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OpportunityBulkJobSummaryList) -> list:
    import capo_partnercentral_selling.types.opportunity_bulk_job_summary

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_selling.types.opportunity_bulk_job_summary.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> OpportunityBulkJobSummaryList:
    import capo_partnercentral_selling.types.opportunity_bulk_job_summary

    out: OpportunityBulkJobSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.opportunity_bulk_job_summary.deserialize_aws_json_1_0(
                item
            )
        )
    return out
