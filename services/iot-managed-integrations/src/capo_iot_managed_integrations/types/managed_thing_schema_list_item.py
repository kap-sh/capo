"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ManagedThingSchemaListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.capability_id
    import capo_iot_managed_integrations.types.endpoint_id
    import capo_iot_managed_integrations.types.validation_schema


class ManagedThingSchemaListItem(TypedDict, closed=True):
    endpoint_id: NotRequired[
        "capo_iot_managed_integrations.types.endpoint_id.EndpointId"
    ]
    """<p>The id of the endpoint for a managed thing.</p>"""
    capability_id: NotRequired[
        "capo_iot_managed_integrations.types.capability_id.CapabilityId"
    ]
    """<p>The id of the capability for a managed thing.</p>"""
    schema: NotRequired[
        "capo_iot_managed_integrations.types.validation_schema.ValidationSchema"
    ]
    """<p>The validation schema for one schema item associated with a managed thing.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ManagedThingSchemaListItem:
    out: ManagedThingSchemaListItem = {}  # type: ignore[typeddict-item]
    if data.get("EndpointId") is not None:
        out["endpoint_id"] = data["EndpointId"]
    if data.get("CapabilityId") is not None:
        out["capability_id"] = data["CapabilityId"]
    if data.get("Schema") is not None:
        out["schema"] = data["Schema"]
    return out
