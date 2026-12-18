"""Generated from Smithy shape ``com.amazonaws.medicalimaging#UpdateImageSetMetadataRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medical_imaging.types.datastore_id
    import capo_medical_imaging.types.image_set_external_version_id
    import capo_medical_imaging.types.image_set_id
    import capo_medical_imaging.types.metadata_updates


class UpdateImageSetMetadataRequest(TypedDict, closed=True):
    datastore_id: "capo_medical_imaging.types.datastore_id.DatastoreId"
    """<p>The data store identifier.</p>"""
    image_set_id: "capo_medical_imaging.types.image_set_id.ImageSetId"
    """<p>The image set identifier.</p>"""
    latest_version_id: "capo_medical_imaging.types.image_set_external_version_id.ImageSetExternalVersionId"
    """<p>The latest image set version identifier.</p>"""
    force: NotRequired["bool"]
    """<p>Setting this flag will force the <code>UpdateImageSetMetadata</code> operation for the following attributes:</p> <ul> <li> <p> <code>Tag.StudyInstanceUID</code>, <code>Tag.SeriesInstanceUID</code>, <code>Tag.SOPInstanceUID</code>, and <code>Tag.StudyID</code> </p> </li> <li> <p>Adding, removing, or updating private tags for an individual SOP Instance</p> </li> </ul>"""
    include_study_image_sets: NotRequired["bool"]
    """<p>Flag to apply the metadata updates to all image sets in the same Study as the requested image set ID.</p>"""
    update_image_set_metadata_updates: (
        "capo_medical_imaging.types.metadata_updates.MetadataUpdates"
    )
    """<p>Update image set metadata updates.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateImageSetMetadataRequest) -> dict:
    out: dict = {}
    import capo_medical_imaging.types.metadata_updates

    out["updateImageSetMetadataUpdates"] = (
        capo_medical_imaging.types.metadata_updates.serialize_json(
            value["update_image_set_metadata_updates"]
        )
    )
    return out


def deserialize_json(data: dict) -> UpdateImageSetMetadataRequest:
    out: UpdateImageSetMetadataRequest = {}  # type: ignore[typeddict-item]
    if data.get("datastoreId") is not None:
        out["datastore_id"] = data["datastoreId"]
    else:
        out["datastore_id"] = ""
    if data.get("imageSetId") is not None:
        out["image_set_id"] = data["imageSetId"]
    else:
        out["image_set_id"] = ""
    if data.get("latestVersionId") is not None:
        out["latest_version_id"] = data["latestVersionId"]
    else:
        out["latest_version_id"] = ""
    if data.get("force") is not None:
        out["force"] = data["force"]
    if data.get("includeStudyImageSets") is not None:
        out["include_study_image_sets"] = data["includeStudyImageSets"]
    if data.get("updateImageSetMetadataUpdates") is not None:
        import capo_medical_imaging.types.metadata_updates

        out["update_image_set_metadata_updates"] = (
            capo_medical_imaging.types.metadata_updates.deserialize_json(
                data["updateImageSetMetadataUpdates"]
            )
        )
    else:
        out["update_image_set_metadata_updates"] = {"$unknown": {"name": ""}}
    return out


def redact_sensitive(value: UpdateImageSetMetadataRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "update_image_set_metadata_updates" in value:
        import capo_medical_imaging.types.metadata_updates

        out["update_image_set_metadata_updates"] = (
            capo_medical_imaging.types.metadata_updates.redact_sensitive(
                value["update_image_set_metadata_updates"]
            )
        )
    return out
