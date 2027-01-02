"""Generated from Smithy shape ``com.amazonaws.s3tables#PutTableBucketMaintenanceConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.table_bucket_arn
    import capo_s3tables.types.table_bucket_maintenance_configuration_value
    import capo_s3tables.types.table_bucket_maintenance_type


class PutTableBucketMaintenanceConfigurationRequest(TypedDict, closed=True):
    table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN"
    """<p>The Amazon Resource Name (ARN) of the table bucket associated with the maintenance configuration.</p>"""
    type: "capo_s3tables.types.table_bucket_maintenance_type.TableBucketMaintenanceType"
    """<p>The type of the maintenance configuration.</p>"""
    value: "capo_s3tables.types.table_bucket_maintenance_configuration_value.TableBucketMaintenanceConfigurationValue"
    """<p>Defines the values of the maintenance configuration for the table bucket.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutTableBucketMaintenanceConfigurationRequest) -> dict:
    out: dict = {}
    import capo_s3tables.types.table_bucket_maintenance_configuration_value

    out["value"] = (
        capo_s3tables.types.table_bucket_maintenance_configuration_value._serialize_json(
            value["value"]
        )
    )
    return out
