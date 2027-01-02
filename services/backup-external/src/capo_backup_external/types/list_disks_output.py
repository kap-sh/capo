"""Generated from Smithy shape ``com.amazonaws.backupexternal#ListDisksOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.disk_summary_list


class ListDisksOutput(TypedDict, closed=True):
    disks: "capo_backup_external.types.disk_summary_list.DiskSummaryList"
    """The list of disks attached to the appliance node."""
    next_token: NotRequired["str"]
    """The token to use to retrieve the next page of results. If there are no additional results, this value is not returned."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDisksOutput:
    out: ListDisksOutput = {}  # type: ignore[typeddict-item]
    if data.get("Disks") is not None:
        import capo_backup_external.types.disk_summary_list

        out["disks"] = capo_backup_external.types.disk_summary_list._deserialize_json(
            data["Disks"]
        )
    else:
        out["disks"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
