"""Generated from Smithy shape ``com.amazonaws.glue#ViewValidationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.view_validation

ViewValidationList: TypeAlias = list["capo_glue.types.view_validation.ViewValidation"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ViewValidationList:
    import capo_glue.types.view_validation

    out: ViewValidationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.view_validation._deserialize_aws_json_1_1(item))
    return out
