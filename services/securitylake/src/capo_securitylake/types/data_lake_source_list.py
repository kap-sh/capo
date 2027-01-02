"""Generated from Smithy shape ``com.amazonaws.securitylake#DataLakeSourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securitylake.types.data_lake_source

DataLakeSourceList: TypeAlias = list[
    "capo_securitylake.types.data_lake_source.DataLakeSource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataLakeSourceList:
    import capo_securitylake.types.data_lake_source

    out: DataLakeSourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securitylake.types.data_lake_source._deserialize_json(item))
    return out
