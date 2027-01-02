"""Generated from Smithy shape ``com.amazonaws.finspacedata#CreateDataViewResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.data_view_id
    import capo_finspace_data.types.dataset_id


class CreateDataViewResponse(TypedDict, closed=True):
    dataset_id: NotRequired["capo_finspace_data.types.dataset_id.DatasetId"]
    """<p>The unique identifier of the Dataset used for the Dataview.</p>"""
    data_view_id: NotRequired["capo_finspace_data.types.data_view_id.DataViewId"]
    """<p>The unique identifier for the created Dataview.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateDataViewResponse:
    out: CreateDataViewResponse = {}  # type: ignore[typeddict-item]
    if data.get("datasetId") is not None:
        out["dataset_id"] = data["datasetId"]
    if data.get("dataViewId") is not None:
        out["data_view_id"] = data["dataViewId"]
    return out
