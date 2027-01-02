"""Generated from Smithy shape ``com.amazonaws.personalize#ListDatasetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.datasets
    import capo_personalize.types.next_token


class ListDatasetsResponse(TypedDict, closed=True):
    datasets: NotRequired["capo_personalize.types.datasets.Datasets"]
    """<p>An array of <code>Dataset</code> objects. Each object provides metadata information.</p>"""
    next_token: NotRequired["capo_personalize.types.next_token.NextToken"]
    """<p>A token for getting the next set of datasets (if they exist).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDatasetsResponse:
    out: ListDatasetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("datasets") is not None:
        import capo_personalize.types.datasets

        out["datasets"] = capo_personalize.types.datasets._deserialize_aws_json_1_1(
            data["datasets"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
