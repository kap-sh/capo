"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#MedicalScribePostStreamAnalyticsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.clinical_note_generation_result


class MedicalScribePostStreamAnalyticsResult(TypedDict, closed=True):
    clinical_note_generation_result: NotRequired[
        "capo_transcribe_streaming.types.clinical_note_generation_result.ClinicalNoteGenerationResult"
    ]
    """<p>Provides the Clinical Note Generation result for post-stream analytics.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MedicalScribePostStreamAnalyticsResult:
    out: MedicalScribePostStreamAnalyticsResult = {}  # type: ignore[typeddict-item]
    if data.get("ClinicalNoteGenerationResult") is not None:
        import capo_transcribe_streaming.types.clinical_note_generation_result

        out["clinical_note_generation_result"] = (
            capo_transcribe_streaming.types.clinical_note_generation_result._deserialize_json(
                data["ClinicalNoteGenerationResult"]
            )
        )
    return out
