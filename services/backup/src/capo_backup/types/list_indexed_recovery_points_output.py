"""Generated from Smithy shape ``com.amazonaws.backup#ListIndexedRecoveryPointsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.indexed_recovery_point_list
    import capo_backup.types.string


class ListIndexedRecoveryPointsOutput(TypedDict, closed=True):
    indexed_recovery_points: NotRequired[
        "capo_backup.types.indexed_recovery_point_list.IndexedRecoveryPointList"
    ]
    """<p>This is a list of recovery points that have an associated index, belonging to the specified account.</p>"""
    next_token: NotRequired["capo_backup.types.string.string"]
    """<p>The next item following a partial list of returned recovery points.</p> <p>For example, if a request is made to return <code>MaxResults</code> number of indexed recovery points, <code>NextToken</code> allows you to return more items in your list starting at the location pointed to by the next token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListIndexedRecoveryPointsOutput:
    out: ListIndexedRecoveryPointsOutput = {}  # type: ignore[typeddict-item]
    if data.get("IndexedRecoveryPoints") is not None:
        import capo_backup.types.indexed_recovery_point_list

        out["indexed_recovery_points"] = (
            capo_backup.types.indexed_recovery_point_list._deserialize_json(
                data["IndexedRecoveryPoints"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
