"""Generated from Smithy shape ``com.amazonaws.glue#IntegrationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.integration

IntegrationsList: TypeAlias = list["capo_glue.types.integration.Integration"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> IntegrationsList:
    import capo_glue.types.integration

    out: IntegrationsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.integration._deserialize_aws_json_1_1(item))
    return out
