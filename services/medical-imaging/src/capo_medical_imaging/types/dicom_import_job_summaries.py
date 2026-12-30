"""Generated from Smithy shape ``com.amazonaws.medicalimaging#DICOMImportJobSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medical_imaging.types.dicom_import_job_summary

DICOMImportJobSummaries: TypeAlias = list[
    "capo_medical_imaging.types.dicom_import_job_summary.DICOMImportJobSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> DICOMImportJobSummaries:
    import capo_medical_imaging.types.dicom_import_job_summary

    out: DICOMImportJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_medical_imaging.types.dicom_import_job_summary.deserialize_json(item)
        )
    return out
