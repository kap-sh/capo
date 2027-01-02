"""Generated from Smithy shape ``com.amazonaws.cognitosync#DescribeDatasetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_sync.types.dataset


class DescribeDatasetResponse(TypedDict, closed=True):
    dataset: NotRequired["capo_cognito_sync.types.dataset.Dataset"]
    """Meta data for a collection of data for an identity. An identity can have multiple datasets. A dataset can be general or associated with a particular entity in an application (like a saved game). Datasets are automatically created if they don't exist. Data is synced by dataset, and a dataset can hold up to 1MB of key-value pairs."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeDatasetResponse:
    out: DescribeDatasetResponse = {}  # type: ignore[typeddict-item]
    if data.get("Dataset") is not None:
        import capo_cognito_sync.types.dataset

        out["dataset"] = capo_cognito_sync.types.dataset._deserialize_json(
            data["Dataset"]
        )
    return out
