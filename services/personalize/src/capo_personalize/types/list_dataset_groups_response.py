"""Generated from Smithy shape ``com.amazonaws.personalize#ListDatasetGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.dataset_groups
    import capo_personalize.types.next_token


class ListDatasetGroupsResponse(TypedDict, closed=True):
    dataset_groups: NotRequired["capo_personalize.types.dataset_groups.DatasetGroups"]
    """<p>The list of your dataset groups.</p>"""
    next_token: NotRequired["capo_personalize.types.next_token.NextToken"]
    """<p>A token for getting the next set of dataset groups (if they exist).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDatasetGroupsResponse:
    out: ListDatasetGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("datasetGroups") is not None:
        import capo_personalize.types.dataset_groups

        out["dataset_groups"] = (
            capo_personalize.types.dataset_groups._deserialize_aws_json_1_1(
                data["datasetGroups"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
