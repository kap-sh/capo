"""Generated from Smithy shape ``com.amazonaws.supplychain#DataLakeNamespaceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_supplychain.types.data_lake_namespace

DataLakeNamespaceList: TypeAlias = list[
    "capo_supplychain.types.data_lake_namespace.DataLakeNamespace"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> DataLakeNamespaceList:
    import capo_supplychain.types.data_lake_namespace

    out: DataLakeNamespaceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_supplychain.types.data_lake_namespace.deserialize_json(item))
    return out
