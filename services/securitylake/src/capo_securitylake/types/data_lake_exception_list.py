"""Generated from Smithy shape ``com.amazonaws.securitylake#DataLakeExceptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securitylake.types.data_lake_exception

DataLakeExceptionList: TypeAlias = list[
    "capo_securitylake.types.data_lake_exception.DataLakeException"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataLakeExceptionList:
    import capo_securitylake.types.data_lake_exception

    out: DataLakeExceptionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securitylake.types.data_lake_exception._deserialize_json(item))
    return out
