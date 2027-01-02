"""Generated from Smithy shape ``com.amazonaws.acm#CustomAttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.custom_attribute

CustomAttributeList: TypeAlias = list["capo_acm.types.custom_attribute.CustomAttribute"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CustomAttributeList:
    import capo_acm.types.custom_attribute

    out: CustomAttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm.types.custom_attribute._deserialize_aws_json_1_1(item))
    return out
