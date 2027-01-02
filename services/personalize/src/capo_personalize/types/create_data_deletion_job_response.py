"""Generated from Smithy shape ``com.amazonaws.personalize#CreateDataDeletionJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn


class CreateDataDeletionJobResponse(TypedDict, closed=True):
    data_deletion_job_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the data deletion job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateDataDeletionJobResponse:
    out: CreateDataDeletionJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("dataDeletionJobArn") is not None:
        out["data_deletion_job_arn"] = data["dataDeletionJobArn"]
    return out
