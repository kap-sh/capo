"""Generated from Smithy shape ``com.amazonaws.fms#EntriesWithConflicts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fms.types.entry_description

EntriesWithConflicts: TypeAlias = list[
    "capo_fms.types.entry_description.EntryDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EntriesWithConflicts:
    import capo_fms.types.entry_description

    out: EntriesWithConflicts = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.entry_description._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> EntriesWithConflicts:
    import capo_fms.types.entry_description

    out: EntriesWithConflicts = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.entry_description._deserialize_cbor(item))
    return out
