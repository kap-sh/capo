"""Generated from Smithy shape ``com.amazonaws.fms#EntryViolations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fms.types.entry_violation

EntryViolations: TypeAlias = list["capo_fms.types.entry_violation.EntryViolation"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EntryViolations:
    import capo_fms.types.entry_violation

    out: EntryViolations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.entry_violation._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> EntryViolations:
    import capo_fms.types.entry_violation

    out: EntryViolations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.entry_violation._deserialize_cbor(item))
    return out
