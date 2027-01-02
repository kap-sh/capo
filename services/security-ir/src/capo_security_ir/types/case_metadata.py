"""Generated from Smithy shape ``com.amazonaws.securityir#CaseMetadata``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_security_ir.types.case_metadata_entry

CaseMetadata: TypeAlias = list[
    "capo_security_ir.types.case_metadata_entry.CaseMetadataEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CaseMetadata) -> list:
    import capo_security_ir.types.case_metadata_entry

    out: list = []
    for item in value:
        out.append(capo_security_ir.types.case_metadata_entry._serialize_json(item))
    return out


def _deserialize_json(data: list) -> CaseMetadata:
    import capo_security_ir.types.case_metadata_entry

    out: CaseMetadata = []
    for item in data:
        if item is None:
            continue
        out.append(capo_security_ir.types.case_metadata_entry._deserialize_json(item))
    return out
