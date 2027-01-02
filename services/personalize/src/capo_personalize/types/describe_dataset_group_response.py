"""Generated from Smithy shape ``com.amazonaws.personalize#DescribeDatasetGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.dataset_group


class DescribeDatasetGroupResponse(TypedDict, closed=True):
    dataset_group: NotRequired["capo_personalize.types.dataset_group.DatasetGroup"]
    """<p>A listing of the dataset group's properties.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDatasetGroupResponse:
    out: DescribeDatasetGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("datasetGroup") is not None:
        import capo_personalize.types.dataset_group

        out["dataset_group"] = (
            capo_personalize.types.dataset_group._deserialize_aws_json_1_1(
                data["datasetGroup"]
            )
        )
    return out
