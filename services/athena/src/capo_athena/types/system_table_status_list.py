"""Generated from Smithy shape ``com.amazonaws.athena#SystemTableStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.system_table_status

SystemTableStatusList: TypeAlias = list[
    "capo_athena.types.system_table_status.SystemTableStatus"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SystemTableStatusList) -> list:
    import capo_athena.types.system_table_status

    out: list = []
    for item in value:
        out.append(capo_athena.types.system_table_status._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SystemTableStatusList:
    import capo_athena.types.system_table_status

    out: SystemTableStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.system_table_status._deserialize_json(item))
    return out
