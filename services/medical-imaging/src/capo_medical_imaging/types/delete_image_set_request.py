"""Generated from Smithy shape ``com.amazonaws.medicalimaging#DeleteImageSetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_medical_imaging.types.datastore_id
    import capo_medical_imaging.types.image_set_id


class DeleteImageSetRequest(TypedDict, closed=True):
    datastore_id: "capo_medical_imaging.types.datastore_id.DatastoreId"
    """<p>The data store identifier.</p>"""
    image_set_id: "capo_medical_imaging.types.image_set_id.ImageSetId"
    """<p>The image set identifier.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteImageSetRequest) -> dict:
    out: dict = {}
    return out
