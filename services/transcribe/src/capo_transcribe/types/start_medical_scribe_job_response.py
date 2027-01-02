"""Generated from Smithy shape ``com.amazonaws.transcribe#StartMedicalScribeJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.medical_scribe_job


class StartMedicalScribeJobResponse(TypedDict, closed=True):
    medical_scribe_job: NotRequired[
        "capo_transcribe.types.medical_scribe_job.MedicalScribeJob"
    ]
    """<p>Provides detailed information about the current Medical Scribe job, including job status and, if applicable, failure reason.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartMedicalScribeJobResponse:
    out: StartMedicalScribeJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("MedicalScribeJob") is not None:
        import capo_transcribe.types.medical_scribe_job

        out["medical_scribe_job"] = (
            capo_transcribe.types.medical_scribe_job._deserialize_aws_json_1_1(
                data["MedicalScribeJob"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> StartMedicalScribeJobResponse:
    out: StartMedicalScribeJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("MedicalScribeJob") is not None:
        import capo_transcribe.types.medical_scribe_job

        out["medical_scribe_job"] = (
            capo_transcribe.types.medical_scribe_job._deserialize_cbor(
                data["MedicalScribeJob"]
            )
        )
    return out
