"""Generated from Smithy shape ``com.amazonaws.rekognition#ListDatasetLabelsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.dataset_label_descriptions
    import capo_rekognition.types.extended_pagination_token


class ListDatasetLabelsResponse(TypedDict, closed=True):
    dataset_label_descriptions: NotRequired[
        "capo_rekognition.types.dataset_label_descriptions.DatasetLabelDescriptions"
    ]
    """<p> A list of the labels in the dataset. </p>"""
    next_token: NotRequired[
        "capo_rekognition.types.extended_pagination_token.ExtendedPaginationToken"
    ]
    """<p>If the previous response was incomplete (because there is more results to retrieve), Amazon Rekognition Custom Labels returns a pagination token in the response. You can use this pagination token to retrieve the next set of results. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDatasetLabelsResponse:
    out: ListDatasetLabelsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DatasetLabelDescriptions") is not None:
        import capo_rekognition.types.dataset_label_descriptions

        out["dataset_label_descriptions"] = (
            capo_rekognition.types.dataset_label_descriptions._deserialize_aws_json_1_1(
                data["DatasetLabelDescriptions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
