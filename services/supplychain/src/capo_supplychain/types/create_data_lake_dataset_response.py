"""Generated from Smithy shape ``com.amazonaws.supplychain#CreateDataLakeDatasetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_supplychain.errors import DeserializationError

if TYPE_CHECKING:
    import capo_supplychain.types.data_lake_dataset


class CreateDataLakeDatasetResponse(TypedDict, closed=True):
    dataset: "capo_supplychain.types.data_lake_dataset.DataLakeDataset"
    """<p>The detail of created dataset.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateDataLakeDatasetResponse:
    out: CreateDataLakeDatasetResponse = {}  # type: ignore[typeddict-item]
    if data.get("dataset") is not None:
        import capo_supplychain.types.data_lake_dataset

        out["dataset"] = capo_supplychain.types.data_lake_dataset._deserialize_json(
            data["dataset"]
        )
    else:
        raise DeserializationError("CreateDataLakeDatasetResponse.dataset required")
    return out
