"""Generated from Smithy shape ``com.amazonaws.mailmanager#ArchivesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mailmanager.types.archive

ArchivesList: TypeAlias = list["capo_mailmanager.types.archive.Archive"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ArchivesList:
    import capo_mailmanager.types.archive

    out: ArchivesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mailmanager.types.archive._deserialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ArchivesList:
    import capo_mailmanager.types.archive

    out: ArchivesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mailmanager.types.archive._deserialize_cbor(item))
    return out
