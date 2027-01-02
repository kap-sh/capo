"""Generated from Smithy shape ``com.amazonaws.s3tables#TableMaintenanceJobStatus``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3tables.types.table_maintenance_job_status_value
    import capo_s3tables.types.table_maintenance_job_type

TableMaintenanceJobStatus: TypeAlias = dict[
    "capo_s3tables.types.table_maintenance_job_type.TableMaintenanceJobType",
    "capo_s3tables.types.table_maintenance_job_status_value.TableMaintenanceJobStatusValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TableMaintenanceJobStatus:
    out: TableMaintenanceJobStatus = {}
    for key, value in data.items():
        import capo_s3tables.types.table_maintenance_job_type

        if value is None:
            continue
        import capo_s3tables.types.table_maintenance_job_status_value

        out[capo_s3tables.types.table_maintenance_job_type._deserialize_json(key)] = (
            capo_s3tables.types.table_maintenance_job_status_value._deserialize_json(
                value
            )
        )
    return out
