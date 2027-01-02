"""Generated from Smithy shape ``com.amazonaws.quicksight#RowLevelPermissionDataSetMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.data_set_entity_resource_id
    import capo_quicksight.types.row_level_permission_data_set

RowLevelPermissionDataSetMap: TypeAlias = dict[
    "capo_quicksight.types.data_set_entity_resource_id.DataSetEntityResourceId",
    "capo_quicksight.types.row_level_permission_data_set.RowLevelPermissionDataSet",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RowLevelPermissionDataSetMap:
    out: RowLevelPermissionDataSetMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_quicksight.types.row_level_permission_data_set

        out[key] = (
            capo_quicksight.types.row_level_permission_data_set._deserialize_json(value)
        )
    return out
