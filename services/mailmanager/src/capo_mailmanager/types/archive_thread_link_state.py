"""Generated from Smithy shape ``com.amazonaws.mailmanager#ArchiveThreadLinkState``."""

from typing import Literal, TypeAlias, cast

"""How a thread entry links to its parent. ParentArchivedMessageId is absent for ROOT, UNLINKED, and CONFLICT. This value lets a client tell a conversation root from an entry whose parent is not in this archive or matches more than one archived message, so it can show holes in the tree."""
ArchiveThreadLinkState: TypeAlias = Literal[
    "ROOT",
    "LINKED",
    "UNLINKED",
    "CONFLICT",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ArchiveThreadLinkState) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> ArchiveThreadLinkState:
    return cast(ArchiveThreadLinkState, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ArchiveThreadLinkState) -> str:
    return value


def deserialize_cbor(data: str) -> ArchiveThreadLinkState:
    return cast(ArchiveThreadLinkState, data)
