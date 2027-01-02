"""Generated from Smithy shape ``com.amazonaws.mq#DescribeUserResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__boolean
    import capo_mq.types.__list_of__string
    import capo_mq.types.__string
    import capo_mq.types.user_pending_changes


class DescribeUserResponse(TypedDict, closed=True):
    broker_id: NotRequired["capo_mq.types.__string.__string"]
    """<p>Required. The unique ID that Amazon MQ generates for the broker.</p>"""
    console_access: NotRequired["capo_mq.types.__boolean.__boolean"]
    """<p>Enables access to the the ActiveMQ Web Console for the ActiveMQ user.</p>"""
    groups: NotRequired["capo_mq.types.__list_of__string.__listOf__string"]
    """<p>The list of groups (20 maximum) to which the ActiveMQ user belongs. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . _ ~). This value must be 2-100 characters long.</p>"""
    pending: NotRequired["capo_mq.types.user_pending_changes.UserPendingChanges"]
    """<p>The status of the changes pending for the ActiveMQ user.</p>"""
    username: NotRequired["capo_mq.types.__string.__string"]
    """<p>Required. The username of the ActiveMQ user. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . _ ~). This value must be 2-100 characters long.</p>"""
    replication_user: NotRequired["capo_mq.types.__boolean.__boolean"]
    """<p>Describes whether the user is intended for data replication</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeUserResponse:
    out: DescribeUserResponse = {}  # type: ignore[typeddict-item]
    if data.get("brokerId") is not None:
        out["broker_id"] = data["brokerId"]
    if data.get("consoleAccess") is not None:
        out["console_access"] = data["consoleAccess"]
    if data.get("groups") is not None:
        import capo_mq.types.__list_of__string

        out["groups"] = capo_mq.types.__list_of__string._deserialize_json(
            data["groups"]
        )
    if data.get("pending") is not None:
        import capo_mq.types.user_pending_changes

        out["pending"] = capo_mq.types.user_pending_changes._deserialize_json(
            data["pending"]
        )
    if data.get("username") is not None:
        out["username"] = data["username"]
    if data.get("replicationUser") is not None:
        out["replication_user"] = data["replicationUser"]
    return out
