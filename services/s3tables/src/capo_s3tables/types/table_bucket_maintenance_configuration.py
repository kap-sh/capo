"""Generated from Smithy shape ``com.amazonaws.s3tables#TableBucketMaintenanceConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3tables.types.table_bucket_maintenance_configuration_value
    import capo_s3tables.types.table_bucket_maintenance_type

TableBucketMaintenanceConfiguration: TypeAlias = dict[
    "capo_s3tables.types.table_bucket_maintenance_type.TableBucketMaintenanceType",
    "capo_s3tables.types.table_bucket_maintenance_configuration_value.TableBucketMaintenanceConfigurationValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TableBucketMaintenanceConfiguration:
    out: TableBucketMaintenanceConfiguration = {}
    for key, value in data.items():
        import capo_s3tables.types.table_bucket_maintenance_type

        if value is None:
            continue
        import capo_s3tables.types.table_bucket_maintenance_configuration_value

        out[
            capo_s3tables.types.table_bucket_maintenance_type._deserialize_json(key)
        ] = capo_s3tables.types.table_bucket_maintenance_configuration_value._deserialize_json(
            value
        )
    return out
