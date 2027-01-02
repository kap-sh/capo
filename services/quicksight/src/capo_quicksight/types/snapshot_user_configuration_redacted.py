"""Generated from Smithy shape ``com.amazonaws.quicksight#SnapshotUserConfigurationRedacted``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.snapshot_anonymous_user_redacted_list


class SnapshotUserConfigurationRedacted(TypedDict, closed=True):
    anonymous_users: NotRequired[
        "capo_quicksight.types.snapshot_anonymous_user_redacted_list.SnapshotAnonymousUserRedactedList"
    ]
    """<p> An array of records that describe anonymous users that the dashboard snapshot is generated for. Sensitive user information is excluded. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SnapshotUserConfigurationRedacted:
    out: SnapshotUserConfigurationRedacted = {}  # type: ignore[typeddict-item]
    if data.get("AnonymousUsers") is not None:
        import capo_quicksight.types.snapshot_anonymous_user_redacted_list

        out["anonymous_users"] = (
            capo_quicksight.types.snapshot_anonymous_user_redacted_list._deserialize_json(
                data["AnonymousUsers"]
            )
        )
    return out
