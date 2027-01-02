"""Generated from Smithy shape ``com.amazonaws.mailmanager#ArchiveMessageThread``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mailmanager.types.archive_thread_message_list
    import capo_mailmanager.types.archive_thread_status


class ArchiveMessageThread(TypedDict, closed=True):
    status: "capo_mailmanager.types.archive_thread_status.ArchiveThreadStatus"
    """<p>Specifies whether <code>Messages</code> holds every archived message of the conversation. Valid values:</p> <ul> <li> <p> <code>COMPLETE</code> – <code>Messages</code> holds every archived message of the conversation.</p> </li> <li> <p> <code>TRUNCATED</code> – The conversation has more archived messages than <code>Messages</code> holds.</p> </li> </ul>"""
    messages: (
        "capo_mailmanager.types.archive_thread_message_list.ArchiveThreadMessageList"
    )
    """<p>The entries of the thread, ordered by <code>ReceivedTimestamp</code> and then by <code>ArchivedMessageId</code>. When <code>Status</code> is <code>TRUNCATED</code>, this list holds at most 100 consecutive entries around the requested message.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ArchiveMessageThread:
    out: ArchiveMessageThread = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_mailmanager.types.archive_thread_status

        out["status"] = (
            capo_mailmanager.types.archive_thread_status._deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_mailmanager.types.archive_thread_status.ArchiveThreadStatus", ""
        )
    if data.get("Messages") is not None:
        import capo_mailmanager.types.archive_thread_message_list

        out["messages"] = (
            capo_mailmanager.types.archive_thread_message_list._deserialize_aws_json_1_0(
                data["Messages"]
            )
        )
    else:
        out["messages"] = []
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ArchiveMessageThread:
    out: ArchiveMessageThread = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_mailmanager.types.archive_thread_status

        out["status"] = capo_mailmanager.types.archive_thread_status._deserialize_cbor(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_mailmanager.types.archive_thread_status.ArchiveThreadStatus", ""
        )
    if data.get("Messages") is not None:
        import capo_mailmanager.types.archive_thread_message_list

        out["messages"] = (
            capo_mailmanager.types.archive_thread_message_list._deserialize_cbor(
                data["Messages"]
            )
        )
    else:
        out["messages"] = []
    return out
