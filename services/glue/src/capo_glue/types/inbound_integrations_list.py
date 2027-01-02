"""Generated from Smithy shape ``com.amazonaws.glue#InboundIntegrationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.inbound_integration

InboundIntegrationsList: TypeAlias = list[
    "capo_glue.types.inbound_integration.InboundIntegration"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InboundIntegrationsList:
    import capo_glue.types.inbound_integration

    out: InboundIntegrationsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.inbound_integration._deserialize_aws_json_1_1(item))
    return out
