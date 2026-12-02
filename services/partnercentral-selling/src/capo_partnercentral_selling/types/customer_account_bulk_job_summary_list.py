"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#CustomerAccountBulkJobSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.customer_account_bulk_job_summary

CustomerAccountBulkJobSummaryList: TypeAlias = list[
    "capo_partnercentral_selling.types.customer_account_bulk_job_summary.CustomerAccountBulkJobSummary"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CustomerAccountBulkJobSummaryList) -> list:
    import capo_partnercentral_selling.types.customer_account_bulk_job_summary

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_selling.types.customer_account_bulk_job_summary.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> CustomerAccountBulkJobSummaryList:
    import capo_partnercentral_selling.types.customer_account_bulk_job_summary

    out: CustomerAccountBulkJobSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.customer_account_bulk_job_summary.deserialize_aws_json_1_0(
                item
            )
        )
    return out
