"""Generated from Smithy shape ``com.amazonaws.s3tables#TableMaintenanceConfigurationValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.maintenance_status
    import capo_s3tables.types.table_maintenance_settings


class TableMaintenanceConfigurationValue(TypedDict, closed=True):
    status: NotRequired["capo_s3tables.types.maintenance_status.MaintenanceStatus"]
    """<p>The status of the maintenance configuration.</p>"""
    settings: NotRequired[
        "capo_s3tables.types.table_maintenance_settings.TableMaintenanceSettings"
    ]
    """<p>Contains details about the settings for the maintenance configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TableMaintenanceConfigurationValue) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_s3tables.types.maintenance_status

        out["status"] = capo_s3tables.types.maintenance_status._serialize_json(
            value["status"]
        )
    if "settings" in value:
        import capo_s3tables.types.table_maintenance_settings

        out["settings"] = (
            capo_s3tables.types.table_maintenance_settings._serialize_json(
                value["settings"]
            )
        )
    return out


def _deserialize_json(data: dict) -> TableMaintenanceConfigurationValue:
    out: TableMaintenanceConfigurationValue = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_s3tables.types.maintenance_status

        out["status"] = capo_s3tables.types.maintenance_status._deserialize_json(
            data["status"]
        )
    if data.get("settings") is not None:
        import capo_s3tables.types.table_maintenance_settings

        out["settings"] = (
            capo_s3tables.types.table_maintenance_settings._deserialize_json(
                data["settings"]
            )
        )
    return out
