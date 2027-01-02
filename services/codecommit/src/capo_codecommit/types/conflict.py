"""Generated from Smithy shape ``com.amazonaws.codecommit#Conflict``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.conflict_metadata
    import capo_codecommit.types.merge_hunks


class Conflict(TypedDict, closed=True):
    conflict_metadata: NotRequired[
        "capo_codecommit.types.conflict_metadata.ConflictMetadata"
    ]
    """<p>Metadata about a conflict in a merge operation.</p>"""
    merge_hunks: NotRequired["capo_codecommit.types.merge_hunks.MergeHunks"]
    """<p>A list of hunks that contain the differences between files or lines causing the conflict.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Conflict:
    out: Conflict = {}  # type: ignore[typeddict-item]
    if data.get("conflictMetadata") is not None:
        import capo_codecommit.types.conflict_metadata

        out["conflict_metadata"] = (
            capo_codecommit.types.conflict_metadata._deserialize_aws_json_1_1(
                data["conflictMetadata"]
            )
        )
    if data.get("mergeHunks") is not None:
        import capo_codecommit.types.merge_hunks

        out["merge_hunks"] = (
            capo_codecommit.types.merge_hunks._deserialize_aws_json_1_1(
                data["mergeHunks"]
            )
        )
    return out
