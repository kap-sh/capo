"""Generated from Smithy shape ``com.amazonaws.medicalimaging#ImportConfiguration``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_medical_imaging.errors import DeserializationError, SerializationError
from capo_medical_imaging.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_medical_imaging.types.dicom_json_metadata_import_configuration


class ImportConfigurationDicomJsonMetadataImportConfigurationMember(
    TypedDict, closed=True
):
    dicomJsonMetadataImportConfiguration: "capo_medical_imaging.types.dicom_json_metadata_import_configuration.DicomJsonMetadataImportConfiguration"


ImportConfiguration: TypeAlias = (
    ImportConfigurationDicomJsonMetadataImportConfigurationMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ImportConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ImportConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "dicomJsonMetadataImportConfiguration" in value:
        import capo_medical_imaging.types.dicom_json_metadata_import_configuration

        return {
            "dicomJsonMetadataImportConfiguration": capo_medical_imaging.types.dicom_json_metadata_import_configuration._serialize_json(
                value["dicomJsonMetadataImportConfiguration"]
            )
        }
    else:
        raise SerializationError("ImportConfiguration: no variant present")


def _deserialize_json(data: dict) -> ImportConfiguration:
    if data.get("dicomJsonMetadataImportConfiguration") is not None:
        import capo_medical_imaging.types.dicom_json_metadata_import_configuration

        return {
            "dicomJsonMetadataImportConfiguration": capo_medical_imaging.types.dicom_json_metadata_import_configuration._deserialize_json(
                data["dicomJsonMetadataImportConfiguration"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ImportConfiguration: no recognized variant key")


def _redact_sensitive(value: ImportConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "dicomJsonMetadataImportConfiguration" in value:
        import capo_medical_imaging.types.dicom_json_metadata_import_configuration

        out["dicomJsonMetadataImportConfiguration"] = (
            capo_medical_imaging.types.dicom_json_metadata_import_configuration._redact_sensitive(
                value["dicomJsonMetadataImportConfiguration"]
            )
        )
    return out
