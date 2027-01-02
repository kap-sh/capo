"""Generated from Smithy shape ``com.amazonaws.lakeformation#DataLakePrincipalList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.data_lake_principal

DataLakePrincipalList: TypeAlias = list[
    "capo_lakeformation.types.data_lake_principal.DataLakePrincipal"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataLakePrincipalList) -> list:
    import capo_lakeformation.types.data_lake_principal

    out: list = []
    for item in value:
        out.append(capo_lakeformation.types.data_lake_principal._serialize_json(item))
    return out


def _deserialize_json(data: list) -> DataLakePrincipalList:
    import capo_lakeformation.types.data_lake_principal

    out: DataLakePrincipalList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lakeformation.types.data_lake_principal._deserialize_json(item))
    return out
