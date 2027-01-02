"""Generated from Smithy shape ``com.amazonaws.mpa#StartActiveApprovalTeamDeletionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mpa.types.iso_timestamp


class StartActiveApprovalTeamDeletionResponse(TypedDict, closed=True):
    deletion_completion_time: NotRequired["capo_mpa.types.iso_timestamp.IsoTimestamp"]
    """<p>Timestamp when the deletion process is scheduled to complete.</p>"""
    deletion_start_time: NotRequired["capo_mpa.types.iso_timestamp.IsoTimestamp"]
    """<p>Timestamp when the deletion process was initiated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartActiveApprovalTeamDeletionResponse:
    out: StartActiveApprovalTeamDeletionResponse = {}  # type: ignore[typeddict-item]
    if data.get("DeletionCompletionTime") is not None:
        import capo_mpa.types.iso_timestamp

        out["deletion_completion_time"] = (
            capo_mpa.types.iso_timestamp._deserialize_json(
                data["DeletionCompletionTime"]
            )
        )
    if data.get("DeletionStartTime") is not None:
        import capo_mpa.types.iso_timestamp

        out["deletion_start_time"] = capo_mpa.types.iso_timestamp._deserialize_json(
            data["DeletionStartTime"]
        )
    return out
