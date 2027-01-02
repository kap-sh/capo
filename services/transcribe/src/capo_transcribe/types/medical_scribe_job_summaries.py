"""Generated from Smithy shape ``com.amazonaws.transcribe#MedicalScribeJobSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe.types.medical_scribe_job_summary

MedicalScribeJobSummaries: TypeAlias = list[
    "capo_transcribe.types.medical_scribe_job_summary.MedicalScribeJobSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MedicalScribeJobSummaries:
    import capo_transcribe.types.medical_scribe_job_summary

    out: MedicalScribeJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transcribe.types.medical_scribe_job_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> MedicalScribeJobSummaries:
    import capo_transcribe.types.medical_scribe_job_summary

    out: MedicalScribeJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transcribe.types.medical_scribe_job_summary._deserialize_cbor(item)
        )
    return out
