"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#GetManagedThingCapabilitiesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.capabilities
    import capo_iot_managed_integrations.types.capability_report
    import capo_iot_managed_integrations.types.managed_thing_id


class GetManagedThingCapabilitiesResponse(TypedDict, closed=True):
    managed_thing_id: NotRequired[
        "capo_iot_managed_integrations.types.managed_thing_id.ManagedThingId"
    ]
    """<p>The id of the device.</p>"""
    capabilities: NotRequired[
        "capo_iot_managed_integrations.types.capabilities.Capabilities"
    ]
    """<p>The capabilities of the device such as light bulb.</p>"""
    capability_report: NotRequired[
        "capo_iot_managed_integrations.types.capability_report.CapabilityReport"
    ]
    """<p>A report of the capabilities for the managed thing.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetManagedThingCapabilitiesResponse:
    out: GetManagedThingCapabilitiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ManagedThingId") is not None:
        out["managed_thing_id"] = data["ManagedThingId"]
    if data.get("Capabilities") is not None:
        out["capabilities"] = data["Capabilities"]
    if data.get("CapabilityReport") is not None:
        import capo_iot_managed_integrations.types.capability_report

        out["capability_report"] = (
            capo_iot_managed_integrations.types.capability_report._deserialize_json(
                data["CapabilityReport"]
            )
        )
    return out
