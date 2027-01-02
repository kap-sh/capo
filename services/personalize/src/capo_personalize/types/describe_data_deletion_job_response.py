"""Generated from Smithy shape ``com.amazonaws.personalize#DescribeDataDeletionJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.data_deletion_job


class DescribeDataDeletionJobResponse(TypedDict, closed=True):
    data_deletion_job: NotRequired[
        "capo_personalize.types.data_deletion_job.DataDeletionJob"
    ]
    """<p>Information about the data deletion job, including the status.</p> <p>The status is one of the following values:</p> <ul> <li> <p>PENDING</p> </li> <li> <p>IN_PROGRESS</p> </li> <li> <p>COMPLETED</p> </li> <li> <p>FAILED</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDataDeletionJobResponse:
    out: DescribeDataDeletionJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("dataDeletionJob") is not None:
        import capo_personalize.types.data_deletion_job

        out["data_deletion_job"] = (
            capo_personalize.types.data_deletion_job._deserialize_aws_json_1_1(
                data["dataDeletionJob"]
            )
        )
    return out
