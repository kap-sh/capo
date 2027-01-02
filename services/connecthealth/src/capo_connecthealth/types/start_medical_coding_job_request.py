"""Generated from Smithy shape ``com.amazonaws.connecthealth#StartMedicalCodingJobRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connecthealth.types.dataset_id
    import capo_connecthealth.types.domain_id
    import capo_connecthealth.types.medical_codes_encounter_context
    import capo_connecthealth.types.medical_codes_patient_context
    import capo_connecthealth.types.medical_coding_output_data_config
    import capo_connecthealth.types.non_empty_string
    import capo_connecthealth.types.sensitive_non_empty_string


class StartMedicalCodingJobRequest(TypedDict, closed=True):
    domain_id: "capo_connecthealth.types.domain_id.DomainId"
    """<p>The unique identifier of the parent Domain.</p>"""
    text: "capo_connecthealth.types.sensitive_non_empty_string.SensitiveNonEmptyString"
    """<p>The clinical text to generate medical codes for, such as a clinical note.</p>"""
    patient_context: NotRequired[
        "capo_connecthealth.types.medical_codes_patient_context.MedicalCodesPatientContext"
    ]
    """<p>Patient context for the job. Providing this information can improve the accuracy of the medical codes.</p>"""
    encounter_context: NotRequired[
        "capo_connecthealth.types.medical_codes_encounter_context.MedicalCodesEncounterContext"
    ]
    """<p>Encounter context for the job. Providing this information can improve the accuracy of the medical codes.</p>"""
    output_data_config: "capo_connecthealth.types.medical_coding_output_data_config.MedicalCodingOutputDataConfig"
    """<p>The output configuration for the job.</p>"""
    dataset_id: NotRequired["capo_connecthealth.types.dataset_id.DatasetId"]
    """<p>The unique identifier of an ACTIVE medical coding dataset in the Domain to code against. If you don't specify a dataset, the job uses the general medical coding knowledge base.</p>"""
    client_token: NotRequired[
        "capo_connecthealth.types.non_empty_string.NonEmptyString"
    ]
    """<p>Unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartMedicalCodingJobRequest) -> dict:
    out: dict = {}
    out["text"] = value["text"]
    if "patient_context" in value:
        import capo_connecthealth.types.medical_codes_patient_context

        out["patientContext"] = (
            capo_connecthealth.types.medical_codes_patient_context._serialize_json(
                value["patient_context"]
            )
        )
    if "encounter_context" in value:
        import capo_connecthealth.types.medical_codes_encounter_context

        out["encounterContext"] = (
            capo_connecthealth.types.medical_codes_encounter_context._serialize_json(
                value["encounter_context"]
            )
        )
    import capo_connecthealth.types.medical_coding_output_data_config

    out["outputDataConfig"] = (
        capo_connecthealth.types.medical_coding_output_data_config._serialize_json(
            value["output_data_config"]
        )
    )
    if "dataset_id" in value:
        out["datasetId"] = value["dataset_id"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def _redact_sensitive(value: StartMedicalCodingJobRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "text" in value:
        out["text"] = "*** Sensitive Data Redacted ***"
    if "patient_context" in value:
        import capo_connecthealth.types.medical_codes_patient_context

        out["patient_context"] = (
            capo_connecthealth.types.medical_codes_patient_context._redact_sensitive(
                value["patient_context"]
            )
        )
    if "encounter_context" in value:
        import capo_connecthealth.types.medical_codes_encounter_context

        out["encounter_context"] = (
            capo_connecthealth.types.medical_codes_encounter_context._redact_sensitive(
                value["encounter_context"]
            )
        )
    return out
