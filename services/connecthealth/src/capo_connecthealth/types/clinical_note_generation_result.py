"""Generated from Smithy shape ``com.amazonaws.connecthealth#ClinicalNoteGenerationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connecthealth.types.artifact_details


class ClinicalNoteGenerationResult(TypedDict, closed=True):
    note_result: NotRequired[
        "capo_connecthealth.types.artifact_details.ArtifactDetails"
    ]
    """<p>Details about the generated clinical note</p>"""
    transcript_result: NotRequired[
        "capo_connecthealth.types.artifact_details.ArtifactDetails"
    ]
    """<p>Details about the generated transcript</p>"""
    after_visit_summary_result: NotRequired[
        "capo_connecthealth.types.artifact_details.ArtifactDetails"
    ]
    """<p>Details about the generated after visit summary</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ClinicalNoteGenerationResult:
    out: ClinicalNoteGenerationResult = {}  # type: ignore[typeddict-item]
    if data.get("noteResult") is not None:
        import capo_connecthealth.types.artifact_details

        out["note_result"] = (
            capo_connecthealth.types.artifact_details._deserialize_json(
                data["noteResult"]
            )
        )
    if data.get("transcriptResult") is not None:
        import capo_connecthealth.types.artifact_details

        out["transcript_result"] = (
            capo_connecthealth.types.artifact_details._deserialize_json(
                data["transcriptResult"]
            )
        )
    if data.get("afterVisitSummaryResult") is not None:
        import capo_connecthealth.types.artifact_details

        out["after_visit_summary_result"] = (
            capo_connecthealth.types.artifact_details._deserialize_json(
                data["afterVisitSummaryResult"]
            )
        )
    return out
