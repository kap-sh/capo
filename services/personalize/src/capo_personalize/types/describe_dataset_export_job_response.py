"""Generated from Smithy shape ``com.amazonaws.personalize#DescribeDatasetExportJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.dataset_export_job


class DescribeDatasetExportJobResponse(TypedDict, closed=True):
    dataset_export_job: NotRequired[
        "capo_personalize.types.dataset_export_job.DatasetExportJob"
    ]
    """<p>Information about the dataset export job, including the status.</p> <p>The status is one of the following values:</p> <ul> <li> <p>CREATE PENDING</p> </li> <li> <p>CREATE IN_PROGRESS</p> </li> <li> <p>ACTIVE</p> </li> <li> <p>CREATE FAILED</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDatasetExportJobResponse:
    out: DescribeDatasetExportJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("datasetExportJob") is not None:
        import capo_personalize.types.dataset_export_job

        out["dataset_export_job"] = (
            capo_personalize.types.dataset_export_job._deserialize_aws_json_1_1(
                data["datasetExportJob"]
            )
        )
    return out
