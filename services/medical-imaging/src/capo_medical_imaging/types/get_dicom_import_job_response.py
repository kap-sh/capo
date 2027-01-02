"""Generated from Smithy shape ``com.amazonaws.medicalimaging#GetDICOMImportJobResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_medical_imaging.errors import DeserializationError

if TYPE_CHECKING:
    import capo_medical_imaging.types.dicom_import_job_properties


class GetDICOMImportJobResponse(TypedDict, closed=True):
    job_properties: "capo_medical_imaging.types.dicom_import_job_properties.DICOMImportJobProperties"
    """<p>The properties of the import job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDICOMImportJobResponse:
    out: GetDICOMImportJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobProperties") is not None:
        import capo_medical_imaging.types.dicom_import_job_properties

        out["job_properties"] = (
            capo_medical_imaging.types.dicom_import_job_properties._deserialize_json(
                data["jobProperties"]
            )
        )
    else:
        raise DeserializationError("GetDICOMImportJobResponse.job_properties required")
    return out


def _redact_sensitive(value: GetDICOMImportJobResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "job_properties" in value:
        import capo_medical_imaging.types.dicom_import_job_properties

        out["job_properties"] = (
            capo_medical_imaging.types.dicom_import_job_properties._redact_sensitive(
                value["job_properties"]
            )
        )
    return out
