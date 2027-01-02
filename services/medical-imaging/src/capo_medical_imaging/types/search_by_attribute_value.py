"""Generated from Smithy shape ``com.amazonaws.medicalimaging#SearchByAttributeValue``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_medical_imaging.errors import SerializationError
from capo_medical_imaging.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_medical_imaging.types.date
    import capo_medical_imaging.types.dicom_accession_number
    import capo_medical_imaging.types.dicom_patient_id
    import capo_medical_imaging.types.dicom_series_instance_uid
    import capo_medical_imaging.types.dicom_study_date_and_time
    import capo_medical_imaging.types.dicom_study_id
    import capo_medical_imaging.types.dicom_study_instance_uid


class SearchByAttributeValueDICOMPatientIdMember(TypedDict, closed=True):
    DICOMPatientId: "capo_medical_imaging.types.dicom_patient_id.DICOMPatientId"


class SearchByAttributeValueDICOMAccessionNumberMember(TypedDict, closed=True):
    DICOMAccessionNumber: (
        "capo_medical_imaging.types.dicom_accession_number.DICOMAccessionNumber"
    )


class SearchByAttributeValueDICOMStudyIdMember(TypedDict, closed=True):
    DICOMStudyId: "capo_medical_imaging.types.dicom_study_id.DICOMStudyId"


class SearchByAttributeValueDICOMStudyInstanceUIDMember(TypedDict, closed=True):
    DICOMStudyInstanceUID: (
        "capo_medical_imaging.types.dicom_study_instance_uid.DICOMStudyInstanceUID"
    )


class SearchByAttributeValueDICOMSeriesInstanceUIDMember(TypedDict, closed=True):
    DICOMSeriesInstanceUID: (
        "capo_medical_imaging.types.dicom_series_instance_uid.DICOMSeriesInstanceUID"
    )


class SearchByAttributeValueCreatedAtMember(TypedDict, closed=True):
    createdAt: "capo_medical_imaging.types.date.Date"


class SearchByAttributeValueUpdatedAtMember(TypedDict, closed=True):
    updatedAt: "capo_medical_imaging.types.date.Date"


class SearchByAttributeValueDICOMStudyDateAndTimeMember(TypedDict, closed=True):
    DICOMStudyDateAndTime: (
        "capo_medical_imaging.types.dicom_study_date_and_time.DICOMStudyDateAndTime"
    )


class SearchByAttributeValueIsPrimaryMember(TypedDict, closed=True):
    isPrimary: "bool"


SearchByAttributeValue: TypeAlias = (
    SearchByAttributeValueDICOMPatientIdMember
    | SearchByAttributeValueDICOMAccessionNumberMember
    | SearchByAttributeValueDICOMStudyIdMember
    | SearchByAttributeValueDICOMStudyInstanceUIDMember
    | SearchByAttributeValueDICOMSeriesInstanceUIDMember
    | SearchByAttributeValueCreatedAtMember
    | SearchByAttributeValueUpdatedAtMember
    | SearchByAttributeValueDICOMStudyDateAndTimeMember
    | SearchByAttributeValueIsPrimaryMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: SearchByAttributeValue) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SearchByAttributeValue: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "DICOMPatientId" in value:
        return {"DICOMPatientId": value["DICOMPatientId"]}
    elif "DICOMAccessionNumber" in value:
        return {"DICOMAccessionNumber": value["DICOMAccessionNumber"]}
    elif "DICOMStudyId" in value:
        return {"DICOMStudyId": value["DICOMStudyId"]}
    elif "DICOMStudyInstanceUID" in value:
        return {"DICOMStudyInstanceUID": value["DICOMStudyInstanceUID"]}
    elif "DICOMSeriesInstanceUID" in value:
        return {"DICOMSeriesInstanceUID": value["DICOMSeriesInstanceUID"]}
    elif "createdAt" in value:
        import capo_medical_imaging.types.date

        return {
            "createdAt": capo_medical_imaging.types.date._serialize_json(
                value["createdAt"]
            )
        }
    elif "updatedAt" in value:
        import capo_medical_imaging.types.date

        return {
            "updatedAt": capo_medical_imaging.types.date._serialize_json(
                value["updatedAt"]
            )
        }
    elif "DICOMStudyDateAndTime" in value:
        import capo_medical_imaging.types.dicom_study_date_and_time

        return {
            "DICOMStudyDateAndTime": capo_medical_imaging.types.dicom_study_date_and_time._serialize_json(
                value["DICOMStudyDateAndTime"]
            )
        }
    elif "isPrimary" in value:
        return {"isPrimary": value["isPrimary"]}
    else:
        raise SerializationError("SearchByAttributeValue: no variant present")


def _redact_sensitive(value: SearchByAttributeValue) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "DICOMPatientId" in value:
        out["DICOMPatientId"] = "*** Sensitive Data Redacted ***"
    if "DICOMAccessionNumber" in value:
        out["DICOMAccessionNumber"] = "*** Sensitive Data Redacted ***"
    if "DICOMStudyId" in value:
        out["DICOMStudyId"] = "*** Sensitive Data Redacted ***"
    if "DICOMStudyInstanceUID" in value:
        out["DICOMStudyInstanceUID"] = "*** Sensitive Data Redacted ***"
    if "DICOMSeriesInstanceUID" in value:
        out["DICOMSeriesInstanceUID"] = "*** Sensitive Data Redacted ***"
    if "DICOMStudyDateAndTime" in value:
        import capo_medical_imaging.types.dicom_study_date_and_time

        out["DICOMStudyDateAndTime"] = (
            capo_medical_imaging.types.dicom_study_date_and_time._redact_sensitive(
                value["DICOMStudyDateAndTime"]
            )
        )
    return out
