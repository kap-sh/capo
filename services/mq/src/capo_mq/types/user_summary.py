"""Generated from Smithy shape ``com.amazonaws.mq#UserSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__string
    import capo_mq.types.change_type


class UserSummary(TypedDict, closed=True):
    pending_change: NotRequired["capo_mq.types.change_type.ChangeType"]
    """<p>The type of change pending for the broker user.</p>"""
    username: NotRequired["capo_mq.types.__string.__string"]
    """<p>Required. The username of the broker user. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . _ ~). This value must be 2-100 characters long.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UserSummary:
    out: UserSummary = {}  # type: ignore[typeddict-item]
    if data.get("pendingChange") is not None:
        import capo_mq.types.change_type

        out["pending_change"] = capo_mq.types.change_type._deserialize_json(
            data["pendingChange"]
        )
    if data.get("username") is not None:
        out["username"] = data["username"]
    return out
