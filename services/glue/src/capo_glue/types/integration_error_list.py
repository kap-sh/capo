"""Generated from Smithy shape ``com.amazonaws.glue#IntegrationErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.integration_error

IntegrationErrorList: TypeAlias = list[
    "capo_glue.types.integration_error.IntegrationError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> IntegrationErrorList:
    import capo_glue.types.integration_error

    out: IntegrationErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.integration_error._deserialize_aws_json_1_1(item))
    return out
