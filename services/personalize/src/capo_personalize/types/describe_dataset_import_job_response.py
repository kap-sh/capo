"""Generated from Smithy shape ``com.amazonaws.personalize#DescribeDatasetImportJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.dataset_import_job


class DescribeDatasetImportJobResponse(TypedDict, closed=True):
    dataset_import_job: NotRequired[
        "capo_personalize.types.dataset_import_job.DatasetImportJob"
    ]
    """<p>Information about the dataset import job, including the status.</p> <p>The status is one of the following values:</p> <ul> <li> <p>CREATE PENDING</p> </li> <li> <p>CREATE IN_PROGRESS</p> </li> <li> <p>ACTIVE</p> </li> <li> <p>CREATE FAILED</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDatasetImportJobResponse:
    out: DescribeDatasetImportJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("datasetImportJob") is not None:
        import capo_personalize.types.dataset_import_job

        out["dataset_import_job"] = (
            capo_personalize.types.dataset_import_job._deserialize_aws_json_1_1(
                data["datasetImportJob"]
            )
        )
    return out
