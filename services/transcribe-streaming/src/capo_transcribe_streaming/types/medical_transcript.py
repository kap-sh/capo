"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#MedicalTranscript``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.medical_result_list


class MedicalTranscript(TypedDict, closed=True):
    results: NotRequired[
        "capo_transcribe_streaming.types.medical_result_list.MedicalResultList"
    ]
    """<p>Contains a set of transcription results from one or more audio segments, along with additional information per your request parameters. This can include information relating to alternative transcriptions, channel identification, partial result stabilization, language identification, and other transcription-related data.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MedicalTranscript:
    out: MedicalTranscript = {}  # type: ignore[typeddict-item]
    if data.get("Results") is not None:
        import capo_transcribe_streaming.types.medical_result_list

        out["results"] = (
            capo_transcribe_streaming.types.medical_result_list._deserialize_json(
                data["Results"]
            )
        )
    return out
