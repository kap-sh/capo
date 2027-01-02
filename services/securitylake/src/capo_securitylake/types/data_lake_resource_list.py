"""Generated from Smithy shape ``com.amazonaws.securitylake#DataLakeResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securitylake.types.data_lake_resource

DataLakeResourceList: TypeAlias = list[
    "capo_securitylake.types.data_lake_resource.DataLakeResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataLakeResourceList:
    import capo_securitylake.types.data_lake_resource

    out: DataLakeResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securitylake.types.data_lake_resource._deserialize_json(item))
    return out
