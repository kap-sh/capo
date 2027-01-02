"""Generated from Smithy shape ``com.amazonaws.backup#ListBackupSelectionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.backup_selections_list
    import capo_backup.types.string


class ListBackupSelectionsOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_backup.types.string.string"]
    """<p>The next item following a partial list of returned items. For example, if a request is made to return <code>MaxResults</code> number of items, <code>NextToken</code> allows you to return more items in your list starting at the location pointed to by the next token.</p>"""
    backup_selections_list: NotRequired[
        "capo_backup.types.backup_selections_list.BackupSelectionsList"
    ]
    """<p>An array of backup selection list items containing metadata about each resource in the list.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListBackupSelectionsOutput:
    out: ListBackupSelectionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("BackupSelectionsList") is not None:
        import capo_backup.types.backup_selections_list

        out["backup_selections_list"] = (
            capo_backup.types.backup_selections_list._deserialize_json(
                data["BackupSelectionsList"]
            )
        )
    return out
