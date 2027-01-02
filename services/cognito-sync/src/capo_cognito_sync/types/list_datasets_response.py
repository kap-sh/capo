"""Generated from Smithy shape ``com.amazonaws.cognitosync#ListDatasetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_sync.types.dataset_list
    import capo_cognito_sync.types.integer
    import capo_cognito_sync.types.string


class ListDatasetsResponse(TypedDict, closed=True):
    datasets: NotRequired["capo_cognito_sync.types.dataset_list.DatasetList"]
    """A set of datasets."""
    count: "capo_cognito_sync.types.integer.Integer"
    """Number of datasets returned."""
    next_token: NotRequired["capo_cognito_sync.types.string.String"]
    """A pagination token for obtaining the next page of results."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDatasetsResponse:
    out: ListDatasetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Datasets") is not None:
        import capo_cognito_sync.types.dataset_list

        out["datasets"] = capo_cognito_sync.types.dataset_list._deserialize_json(
            data["Datasets"]
        )
    if data.get("Count") is not None:
        out["count"] = data["Count"]
    else:
        out["count"] = 0
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
