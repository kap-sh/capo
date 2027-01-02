"""Generated from Smithy shape ``com.amazonaws.backup#ListRecoveryPointsByLegalHoldOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.recovery_points_list
    import capo_backup.types.string


class ListRecoveryPointsByLegalHoldOutput(TypedDict, closed=True):
    recovery_points: NotRequired[
        "capo_backup.types.recovery_points_list.RecoveryPointsList"
    ]
    """<p>The recovery points.</p>"""
    next_token: NotRequired["capo_backup.types.string.string"]
    """<p>The next item following a partial list of returned resources.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRecoveryPointsByLegalHoldOutput:
    out: ListRecoveryPointsByLegalHoldOutput = {}  # type: ignore[typeddict-item]
    if data.get("RecoveryPoints") is not None:
        import capo_backup.types.recovery_points_list

        out["recovery_points"] = (
            capo_backup.types.recovery_points_list._deserialize_json(
                data["RecoveryPoints"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
