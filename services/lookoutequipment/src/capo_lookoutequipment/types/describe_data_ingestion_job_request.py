"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#DescribeDataIngestionJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.ingestion_job_id


class DescribeDataIngestionJobRequest(TypedDict, closed=True):
    job_id: "capo_lookoutequipment.types.ingestion_job_id.IngestionJobId"
    """<p>The job ID of the data ingestion job. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DescribeDataIngestionJobRequest) -> dict:
    out: dict = {}
    out["JobId"] = value["job_id"]
    return out
