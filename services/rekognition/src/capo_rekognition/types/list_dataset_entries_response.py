"""Generated from Smithy shape ``com.amazonaws.rekognition#ListDatasetEntriesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.dataset_entries
    import capo_rekognition.types.extended_pagination_token


class ListDatasetEntriesResponse(TypedDict, closed=True):
    dataset_entries: NotRequired[
        "capo_rekognition.types.dataset_entries.DatasetEntries"
    ]
    """<p> A list of entries (images) in the dataset. </p>"""
    next_token: NotRequired[
        "capo_rekognition.types.extended_pagination_token.ExtendedPaginationToken"
    ]
    """<p>If the previous response was incomplete (because there is more results to retrieve), Amazon Rekognition Custom Labels returns a pagination token in the response. You can use this pagination token to retrieve the next set of results. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDatasetEntriesResponse:
    out: ListDatasetEntriesResponse = {}  # type: ignore[typeddict-item]
    if data.get("DatasetEntries") is not None:
        import capo_rekognition.types.dataset_entries

        out["dataset_entries"] = (
            capo_rekognition.types.dataset_entries._deserialize_aws_json_1_1(
                data["DatasetEntries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
