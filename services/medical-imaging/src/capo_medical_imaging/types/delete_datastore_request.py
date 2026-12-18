"""Generated from Smithy shape ``com.amazonaws.medicalimaging#DeleteDatastoreRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_medical_imaging.types.datastore_id


class DeleteDatastoreRequest(TypedDict, closed=True):
    datastore_id: "capo_medical_imaging.types.datastore_id.DatastoreId"
    """<p>The data store identifier.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteDatastoreRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteDatastoreRequest:
    out: DeleteDatastoreRequest = {}  # type: ignore[typeddict-item]
    if data.get("datastoreId") is not None:
        out["datastore_id"] = data["datastoreId"]
    else:
        out["datastore_id"] = ""
    return out
