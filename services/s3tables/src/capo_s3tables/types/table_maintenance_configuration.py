"""Generated from Smithy shape ``com.amazonaws.s3tables#TableMaintenanceConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3tables.types.table_maintenance_configuration_value
    import capo_s3tables.types.table_maintenance_type

TableMaintenanceConfiguration: TypeAlias = dict[
    "capo_s3tables.types.table_maintenance_type.TableMaintenanceType",
    "capo_s3tables.types.table_maintenance_configuration_value.TableMaintenanceConfigurationValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TableMaintenanceConfiguration:
    out: TableMaintenanceConfiguration = {}
    for key, value in data.items():
        import capo_s3tables.types.table_maintenance_type

        if value is None:
            continue
        import capo_s3tables.types.table_maintenance_configuration_value

        out[capo_s3tables.types.table_maintenance_type._deserialize_json(key)] = (
            capo_s3tables.types.table_maintenance_configuration_value._deserialize_json(
                value
            )
        )
    return out
