"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#MatterCapabilityReportEndpointSemanticTags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.endpoint_semantic_tag

MatterCapabilityReportEndpointSemanticTags: TypeAlias = list[
    "capo_iot_managed_integrations.types.endpoint_semantic_tag.EndpointSemanticTag"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MatterCapabilityReportEndpointSemanticTags) -> list:
    return list(value)
