"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#StartOpportunityBulkJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.bulk_job_id


class StartOpportunityBulkJobResponse(TypedDict, closed=True):
    job_id: "capo_partnercentral_selling.types.bulk_job_id.BulkJobId"
    """<p>The unique identifier of the bulk job. Use it with the other opportunity bulk job operations.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: StartOpportunityBulkJobResponse) -> dict:
    out: dict = {}
    out["JobId"] = value["job_id"]
    return out


def deserialize_aws_json_1_0(data: dict) -> StartOpportunityBulkJobResponse:
    out: StartOpportunityBulkJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    else:
        out["job_id"] = ""
    return out
