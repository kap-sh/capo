"""Generated from Smithy shape ``com.amazonaws.medicalimaging#MetadataUpdates``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_medical_imaging.errors import SerializationError
from capo_medical_imaging.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_medical_imaging.types.dicom_updates
    import capo_medical_imaging.types.image_set_external_version_id


class MetadataUpdatesDICOMUpdatesMember(TypedDict, closed=True):
    DICOMUpdates: "capo_medical_imaging.types.dicom_updates.DICOMUpdates"


class MetadataUpdatesRevertToVersionIdMember(TypedDict, closed=True):
    revertToVersionId: "capo_medical_imaging.types.image_set_external_version_id.ImageSetExternalVersionId"


MetadataUpdates: TypeAlias = (
    MetadataUpdatesDICOMUpdatesMember
    | MetadataUpdatesRevertToVersionIdMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: MetadataUpdates) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"MetadataUpdates: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "DICOMUpdates" in value:
        import capo_medical_imaging.types.dicom_updates

        return {
            "DICOMUpdates": capo_medical_imaging.types.dicom_updates._serialize_json(
                value["DICOMUpdates"]
            )
        }
    elif "revertToVersionId" in value:
        return {"revertToVersionId": value["revertToVersionId"]}
    else:
        raise SerializationError("MetadataUpdates: no variant present")


def _redact_sensitive(value: MetadataUpdates) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "DICOMUpdates" in value:
        import capo_medical_imaging.types.dicom_updates

        out["DICOMUpdates"] = (
            capo_medical_imaging.types.dicom_updates._redact_sensitive(
                value["DICOMUpdates"]
            )
        )
    return out
