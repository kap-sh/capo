"""Generated from Smithy shape ``com.amazonaws.medicalimaging#GetImageSetMetadataRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medical_imaging.types.datastore_id
    import capo_medical_imaging.types.image_set_external_version_id
    import capo_medical_imaging.types.image_set_id


class GetImageSetMetadataRequest(TypedDict, closed=True):
    datastore_id: "capo_medical_imaging.types.datastore_id.DatastoreId"
    """<p>The data store identifier.</p>"""
    image_set_id: "capo_medical_imaging.types.image_set_id.ImageSetId"
    """<p>The image set identifier.</p>"""
    version_id: NotRequired[
        "capo_medical_imaging.types.image_set_external_version_id.ImageSetExternalVersionId"
    ]
    """<p>The image set version identifier.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetImageSetMetadataRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetImageSetMetadataRequest:
    out: GetImageSetMetadataRequest = {}  # type: ignore[typeddict-item]
    if data.get("datastoreId") is not None:
        out["datastore_id"] = data["datastoreId"]
    else:
        out["datastore_id"] = ""
    if data.get("imageSetId") is not None:
        out["image_set_id"] = data["imageSetId"]
    else:
        out["image_set_id"] = ""
    if data.get("versionId") is not None:
        out["version_id"] = data["versionId"]
    return out
