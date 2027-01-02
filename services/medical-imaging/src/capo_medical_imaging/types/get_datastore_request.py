"""Generated from Smithy shape ``com.amazonaws.medicalimaging#GetDatastoreRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_medical_imaging.types.datastore_id


class GetDatastoreRequest(TypedDict, closed=True):
    datastore_id: "capo_medical_imaging.types.datastore_id.DatastoreId"
    """<p>The data store identifier.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetDatastoreRequest) -> dict:
    out: dict = {}
    return out
