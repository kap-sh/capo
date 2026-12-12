"""Generated from Smithy shape ``com.amazonaws.mailmanager#ArchiveThreadMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_mailmanager.types.archive_thread_link_state
    import capo_mailmanager.types.archived_message_id


class ArchiveThreadMessage(TypedDict, closed=True):
    archived_message_id: "capo_mailmanager.types.archived_message_id.ArchivedMessageId"
    """<p>The archived message ID of the entry. You can use this ID with <code>GetArchiveMessage</code> and <code>GetArchiveMessageContent</code>.</p>"""
    parent_archived_message_id: NotRequired[
        "capo_mailmanager.types.archived_message_id.ArchivedMessageId"
    ]
    """<p>The archived message ID of the parent entry. This member is present only when <code>LinkState</code> is <code>LINKED</code>. When the thread <code>Status</code> is <code>TRUNCATED</code>, the parent can be outside <code>Messages</code>.</p>"""
    received_timestamp: "datetime.datetime"
    """<p>The time that orders the entry in the thread.</p>"""
    link_state: (
        "capo_mailmanager.types.archive_thread_link_state.ArchiveThreadLinkState"
    )
    """<p>How the entry relates to its parent entry in the thread. This is a logical parent-child relationship, not a hyperlink. Valid values:</p> <ul> <li> <p> <code>ROOT</code> – The entry has no parent.</p> </li> <li> <p> <code>LINKED</code> – Exactly one entry of the thread is the parent.</p> </li> <li> <p> <code>UNLINKED</code> – The entry has a parent, but no entry of the thread is that parent.</p> </li> <li> <p> <code>CONFLICT</code> – The entry has a parent, and more than one entry of the thread matches it.</p> </li> </ul>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ArchiveThreadMessage) -> dict:
    out: dict = {}
    out["ArchivedMessageId"] = value["archived_message_id"]
    if "parent_archived_message_id" in value:
        out["ParentArchivedMessageId"] = value["parent_archived_message_id"]
    import capo_mailmanager.types._prelude.timestamp

    out["ReceivedTimestamp"] = (
        capo_mailmanager.types._prelude.timestamp.serialize_aws_json_1_0(
            value["received_timestamp"]
        )
    )
    import capo_mailmanager.types.archive_thread_link_state

    out["LinkState"] = (
        capo_mailmanager.types.archive_thread_link_state.serialize_aws_json_1_0(
            value["link_state"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> ArchiveThreadMessage:
    out: ArchiveThreadMessage = {}  # type: ignore[typeddict-item]
    if data.get("ArchivedMessageId") is not None:
        out["archived_message_id"] = data["ArchivedMessageId"]
    else:
        out["archived_message_id"] = ""
    if data.get("ParentArchivedMessageId") is not None:
        out["parent_archived_message_id"] = data["ParentArchivedMessageId"]
    if data.get("ReceivedTimestamp") is not None:
        import capo_mailmanager.types._prelude.timestamp

        out["received_timestamp"] = (
            capo_mailmanager.types._prelude.timestamp.deserialize_aws_json_1_0(
                data["ReceivedTimestamp"]
            )
        )
    else:
        import datetime

        out["received_timestamp"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("LinkState") is not None:
        import capo_mailmanager.types.archive_thread_link_state

        out["link_state"] = (
            capo_mailmanager.types.archive_thread_link_state.deserialize_aws_json_1_0(
                data["LinkState"]
            )
        )
    else:
        import typing

        out["link_state"] = typing.cast(
            "capo_mailmanager.types.archive_thread_link_state.ArchiveThreadLinkState",
            "",
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ArchiveThreadMessage) -> dict:
    out: dict = {}
    out["ArchivedMessageId"] = value["archived_message_id"]
    if "parent_archived_message_id" in value:
        out["ParentArchivedMessageId"] = value["parent_archived_message_id"]
    import capo_mailmanager.types._prelude.timestamp

    out["ReceivedTimestamp"] = capo_mailmanager.types._prelude.timestamp.serialize_cbor(
        value["received_timestamp"]
    )
    import capo_mailmanager.types.archive_thread_link_state

    out["LinkState"] = capo_mailmanager.types.archive_thread_link_state.serialize_cbor(
        value["link_state"]
    )
    return out


def deserialize_cbor(data: dict) -> ArchiveThreadMessage:
    out: ArchiveThreadMessage = {}  # type: ignore[typeddict-item]
    if data.get("ArchivedMessageId") is not None:
        out["archived_message_id"] = data["ArchivedMessageId"]
    else:
        out["archived_message_id"] = ""
    if data.get("ParentArchivedMessageId") is not None:
        out["parent_archived_message_id"] = data["ParentArchivedMessageId"]
    if data.get("ReceivedTimestamp") is not None:
        import capo_mailmanager.types._prelude.timestamp

        out["received_timestamp"] = (
            capo_mailmanager.types._prelude.timestamp.deserialize_cbor(
                data["ReceivedTimestamp"]
            )
        )
    else:
        import datetime

        out["received_timestamp"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("LinkState") is not None:
        import capo_mailmanager.types.archive_thread_link_state

        out["link_state"] = (
            capo_mailmanager.types.archive_thread_link_state.deserialize_cbor(
                data["LinkState"]
            )
        )
    else:
        import typing

        out["link_state"] = typing.cast(
            "capo_mailmanager.types.archive_thread_link_state.ArchiveThreadLinkState",
            "",
        )
    return out
