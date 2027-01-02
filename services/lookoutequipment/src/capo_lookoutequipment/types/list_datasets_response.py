"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#ListDatasetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.dataset_summaries
    import capo_lookoutequipment.types.next_token


class ListDatasetsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_lookoutequipment.types.next_token.NextToken"]
    """<p> An opaque pagination token indicating where to continue the listing of datasets. </p>"""
    dataset_summaries: NotRequired[
        "capo_lookoutequipment.types.dataset_summaries.DatasetSummaries"
    ]
    """<p>Provides information about the specified dataset, including creation time, dataset ARN, and status. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListDatasetsResponse:
    out: ListDatasetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("DatasetSummaries") is not None:
        import capo_lookoutequipment.types.dataset_summaries

        out["dataset_summaries"] = (
            capo_lookoutequipment.types.dataset_summaries._deserialize_aws_json_1_0(
                data["DatasetSummaries"]
            )
        )
    return out
