"""Generated from Smithy shape ``com.amazonaws.mq#UserPendingChanges``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__boolean
    import capo_mq.types.__list_of__string
    import capo_mq.types.change_type


class UserPendingChanges(TypedDict, closed=True):
    console_access: NotRequired["capo_mq.types.__boolean.__boolean"]
    """<p>Enables access to the the ActiveMQ Web Console for the ActiveMQ user.</p>"""
    groups: NotRequired["capo_mq.types.__list_of__string.__listOf__string"]
    """<p>The list of groups (20 maximum) to which the ActiveMQ user belongs. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . _ ~). This value must be 2-100 characters long.</p>"""
    pending_change: NotRequired["capo_mq.types.change_type.ChangeType"]
    """<p>Required. The type of change pending for the ActiveMQ user.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UserPendingChanges:
    out: UserPendingChanges = {}  # type: ignore[typeddict-item]
    if data.get("consoleAccess") is not None:
        out["console_access"] = data["consoleAccess"]
    if data.get("groups") is not None:
        import capo_mq.types.__list_of__string

        out["groups"] = capo_mq.types.__list_of__string._deserialize_json(
            data["groups"]
        )
    if data.get("pendingChange") is not None:
        import capo_mq.types.change_type

        out["pending_change"] = capo_mq.types.change_type._deserialize_json(
            data["pendingChange"]
        )
    return out
