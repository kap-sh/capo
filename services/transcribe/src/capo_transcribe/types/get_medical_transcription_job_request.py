"""Generated from Smithy shape ``com.amazonaws.transcribe#GetMedicalTranscriptionJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.transcription_job_name


class GetMedicalTranscriptionJobRequest(TypedDict, closed=True):
    medical_transcription_job_name: (
        "capo_transcribe.types.transcription_job_name.TranscriptionJobName"
    )
    """<p>The name of the medical transcription job you want information about. Job names are case sensitive.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetMedicalTranscriptionJobRequest) -> dict:
    out: dict = {}
    out["MedicalTranscriptionJobName"] = value["medical_transcription_job_name"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetMedicalTranscriptionJobRequest) -> dict:
    out: dict = {}
    out["MedicalTranscriptionJobName"] = value["medical_transcription_job_name"]
    return out
