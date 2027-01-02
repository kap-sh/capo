"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#Device``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.capability_schemas
    import capo_iot_managed_integrations.types.connector_device_id
    import capo_iot_managed_integrations.types.connector_device_name
    import capo_iot_managed_integrations.types.device_metadata
    import capo_iot_managed_integrations.types.matter_capability_report


class Device(TypedDict, closed=True):
    connector_device_id: (
        "capo_iot_managed_integrations.types.connector_device_id.ConnectorDeviceId"
    )
    """<p>The device id as defined by the connector.</p> <note> <p>This parameter is used for cloud-to-cloud devices only.</p> </note>"""
    connector_device_name: NotRequired[
        "capo_iot_managed_integrations.types.connector_device_name.ConnectorDeviceName"
    ]
    """<p>The name of the device as defined by the connector.</p>"""
    capability_report: "capo_iot_managed_integrations.types.matter_capability_report.MatterCapabilityReport"
    """<p>The capability report for the device.</p>"""
    capability_schemas: NotRequired[
        "capo_iot_managed_integrations.types.capability_schemas.CapabilitySchemas"
    ]
    """<p>Report of all capabilities supported by the device.</p>"""
    device_metadata: NotRequired[
        "capo_iot_managed_integrations.types.device_metadata.DeviceMetadata"
    ]
    """<p>The metadata attributes for a device.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Device) -> dict:
    out: dict = {}
    out["ConnectorDeviceId"] = value["connector_device_id"]
    if "connector_device_name" in value:
        out["ConnectorDeviceName"] = value["connector_device_name"]
    import capo_iot_managed_integrations.types.matter_capability_report

    out["CapabilityReport"] = (
        capo_iot_managed_integrations.types.matter_capability_report._serialize_json(
            value["capability_report"]
        )
    )
    if "capability_schemas" in value:
        import capo_iot_managed_integrations.types.capability_schemas

        out["CapabilitySchemas"] = (
            capo_iot_managed_integrations.types.capability_schemas._serialize_json(
                value["capability_schemas"]
            )
        )
    if "device_metadata" in value:
        out["DeviceMetadata"] = value["device_metadata"]
    return out


def _redact_sensitive(value: Device) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "connector_device_id" in value:
        out["connector_device_id"] = "*** Sensitive Data Redacted ***"
    return out
