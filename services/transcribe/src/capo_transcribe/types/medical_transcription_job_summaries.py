"""Generated from Smithy shape ``com.amazonaws.transcribe#MedicalTranscriptionJobSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe.types.medical_transcription_job_summary

MedicalTranscriptionJobSummaries: TypeAlias = list[
    "capo_transcribe.types.medical_transcription_job_summary.MedicalTranscriptionJobSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MedicalTranscriptionJobSummaries:
    import capo_transcribe.types.medical_transcription_job_summary

    out: MedicalTranscriptionJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transcribe.types.medical_transcription_job_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> MedicalTranscriptionJobSummaries:
    import capo_transcribe.types.medical_transcription_job_summary

    out: MedicalTranscriptionJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transcribe.types.medical_transcription_job_summary._deserialize_cbor(
                item
            )
        )
    return out
