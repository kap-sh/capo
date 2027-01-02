"""Generated from Smithy shape ``com.amazonaws.connecthealth#MedicalScribePostStreamActionSettings``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connecthealth.types.clinical_note_generation_settings
    import capo_connecthealth.types.medical_code_generation_settings
    import capo_connecthealth.types.s3_uri


class MedicalScribePostStreamActionSettings(TypedDict, closed=True):
    output_s3_uri: "capo_connecthealth.types.s3_uri.S3Uri"
    """<p/>"""
    clinical_note_generation_settings: "capo_connecthealth.types.clinical_note_generation_settings.ClinicalNoteGenerationSettings"
    """<p>Settings for clinical note generation</p>"""
    medical_code_generation_settings: NotRequired[
        "capo_connecthealth.types.medical_code_generation_settings.MedicalCodeGenerationSettings"
    ]
    """<p>Settings for medical code generation. Medical code generation is in preview release and is subject to change.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MedicalScribePostStreamActionSettings) -> dict:
    out: dict = {}
    out["outputS3Uri"] = value["output_s3_uri"]
    import capo_connecthealth.types.clinical_note_generation_settings

    out["clinicalNoteGenerationSettings"] = (
        capo_connecthealth.types.clinical_note_generation_settings._serialize_json(
            value["clinical_note_generation_settings"]
        )
    )
    if "medical_code_generation_settings" in value:
        import capo_connecthealth.types.medical_code_generation_settings

        out["medicalCodeGenerationSettings"] = (
            capo_connecthealth.types.medical_code_generation_settings._serialize_json(
                value["medical_code_generation_settings"]
            )
        )
    return out


def _redact_sensitive(value: MedicalScribePostStreamActionSettings) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "clinical_note_generation_settings" in value:
        import capo_connecthealth.types.clinical_note_generation_settings

        out["clinical_note_generation_settings"] = (
            capo_connecthealth.types.clinical_note_generation_settings._redact_sensitive(
                value["clinical_note_generation_settings"]
            )
        )
    return out
