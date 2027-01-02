"""Generated from Smithy shape ``com.amazonaws.dsql#VersionEntryRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dsql.types.version_entry_request

VersionEntryRequestList: TypeAlias = list[
    "capo_dsql.types.version_entry_request.VersionEntryRequest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: VersionEntryRequestList) -> list:
    import capo_dsql.types.version_entry_request

    out: list = []
    for item in value:
        out.append(capo_dsql.types.version_entry_request._serialize_json(item))
    return out
