"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DeleteDatasetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_iotsitewise.errors import DeserializationError

if TYPE_CHECKING:
    import capo_iotsitewise.types.dataset_status


class DeleteDatasetResponse(TypedDict, closed=True):
    dataset_status: "capo_iotsitewise.types.dataset_status.DatasetStatus"
    """<p>The status of the dataset. This contains the state and any error messages. State is <code>DELETING</code> after a successfull call to this API, and any associated error message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteDatasetResponse:
    out: DeleteDatasetResponse = {}  # type: ignore[typeddict-item]
    if data.get("datasetStatus") is not None:
        import capo_iotsitewise.types.dataset_status

        out["dataset_status"] = capo_iotsitewise.types.dataset_status._deserialize_json(
            data["datasetStatus"]
        )
    else:
        raise DeserializationError("DeleteDatasetResponse.dataset_status required")
    return out
