"""Generated from Smithy shape ``com.amazonaws.mailmanager#ArchiveThreadMessageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mailmanager.types.archive_thread_message

ArchiveThreadMessageList: TypeAlias = list[
    "capo_mailmanager.types.archive_thread_message.ArchiveThreadMessage"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ArchiveThreadMessageList:
    import capo_mailmanager.types.archive_thread_message

    out: ArchiveThreadMessageList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mailmanager.types.archive_thread_message._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ArchiveThreadMessageList:
    import capo_mailmanager.types.archive_thread_message

    out: ArchiveThreadMessageList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mailmanager.types.archive_thread_message._deserialize_cbor(item)
        )
    return out
