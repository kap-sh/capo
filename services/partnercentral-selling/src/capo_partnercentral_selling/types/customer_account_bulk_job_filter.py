"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#CustomerAccountBulkJobFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.bulk_job_arn_or_identifier
    import capo_partnercentral_selling.types.bulk_job_status


class CustomerAccountBulkJobFilter(TypedDict, closed=True):
    identifier: NotRequired[
        "capo_partnercentral_selling.types.bulk_job_arn_or_identifier.BulkJobArnOrIdentifier"
    ]
    """<p>Filters the results to the bulk job with the specified ARN or identifier.</p>"""
    status: NotRequired[
        "capo_partnercentral_selling.types.bulk_job_status.BulkJobStatus"
    ]
    """<p>Filters the results to bulk jobs with the specified status.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CustomerAccountBulkJobFilter) -> dict:
    out: dict = {}
    if "identifier" in value:
        out["Identifier"] = value["identifier"]
    if "status" in value:
        import capo_partnercentral_selling.types.bulk_job_status

        out["Status"] = (
            capo_partnercentral_selling.types.bulk_job_status._serialize_aws_json_1_0(
                value["status"]
            )
        )
    return out
