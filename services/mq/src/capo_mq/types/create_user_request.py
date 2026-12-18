"""Generated from Smithy shape ``com.amazonaws.mq#CreateUserRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__boolean
    import capo_mq.types.__list_of__string
    import capo_mq.types.__string


class CreateUserRequest(TypedDict, closed=True):
    broker_id: "capo_mq.types.__string.__string"
    """<p>The unique ID that Amazon MQ generates for the broker.</p>"""
    console_access: NotRequired["capo_mq.types.__boolean.__boolean"]
    """<p>Enables access to the ActiveMQ Web Console for the ActiveMQ user.</p>"""
    groups: NotRequired["capo_mq.types.__list_of__string.__listOf__string"]
    """<p>The list of groups (20 maximum) to which the ActiveMQ user belongs. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . _ ~). This value must be 2-100 characters long.</p>"""
    password: NotRequired["capo_mq.types.__string.__string"]
    """<p>Required. The password of the user. This value must be at least 12 characters long, must contain at least 4 unique characters, and must not contain commas, colons, or equal signs (,:=).</p>"""
    username: "capo_mq.types.__string.__string"
    """<p>The username of the ActiveMQ user. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . _ ~). This value must be 2-100 characters long.</p>"""
    replication_user: NotRequired["capo_mq.types.__boolean.__boolean"]
    """<p>Defines if this user is intended for CRDR replication purposes.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateUserRequest) -> dict:
    out: dict = {}
    if "console_access" in value:
        out["consoleAccess"] = value["console_access"]
    if "groups" in value:
        import capo_mq.types.__list_of__string

        out["groups"] = capo_mq.types.__list_of__string.serialize_json(value["groups"])
    if "password" in value:
        out["password"] = value["password"]
    if "replication_user" in value:
        out["replicationUser"] = value["replication_user"]
    return out


def deserialize_json(data: dict) -> CreateUserRequest:
    out: CreateUserRequest = {}  # type: ignore[typeddict-item]
    if data.get("BrokerId") is not None:
        out["broker_id"] = data["BrokerId"]
    else:
        out["broker_id"] = ""
    if data.get("consoleAccess") is not None:
        out["console_access"] = data["consoleAccess"]
    if data.get("groups") is not None:
        import capo_mq.types.__list_of__string

        out["groups"] = capo_mq.types.__list_of__string.deserialize_json(data["groups"])
    if data.get("password") is not None:
        out["password"] = data["password"]
    if data.get("Username") is not None:
        out["username"] = data["Username"]
    else:
        out["username"] = ""
    if data.get("replicationUser") is not None:
        out["replication_user"] = data["replicationUser"]
    return out
