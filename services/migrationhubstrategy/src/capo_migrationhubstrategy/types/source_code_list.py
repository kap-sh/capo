"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#SourceCodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.source_code

SourceCodeList: TypeAlias = list[
    "capo_migrationhubstrategy.types.source_code.SourceCode"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SourceCodeList) -> list:
    import capo_migrationhubstrategy.types.source_code

    out: list = []
    for item in value:
        out.append(capo_migrationhubstrategy.types.source_code._serialize_json(item))
    return out
