"""Generated from Smithy shape ``com.amazonaws.mailmanager#ArchiveThreadMessageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mailmanager.types.archive_thread_message

ArchiveThreadMessageList: TypeAlias = list[
    "capo_mailmanager.types.archive_thread_message.ArchiveThreadMessage"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ArchiveThreadMessageList) -> list:
    import capo_mailmanager.types.archive_thread_message

    out: list = []
    for item in value:
        out.append(
            capo_mailmanager.types.archive_thread_message.serialize_aws_json_1_0(item)
        )
    return out


def deserialize_aws_json_1_0(data: list) -> ArchiveThreadMessageList:
    import capo_mailmanager.types.archive_thread_message

    out: ArchiveThreadMessageList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mailmanager.types.archive_thread_message.deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ArchiveThreadMessageList) -> list:
    import capo_mailmanager.types.archive_thread_message

    out: list = []
    for item in value:
        out.append(capo_mailmanager.types.archive_thread_message.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ArchiveThreadMessageList:
    import capo_mailmanager.types.archive_thread_message

    out: ArchiveThreadMessageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mailmanager.types.archive_thread_message.deserialize_cbor(item))
    return out
