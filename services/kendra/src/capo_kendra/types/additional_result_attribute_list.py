"""Generated from Smithy shape ``com.amazonaws.kendra#AdditionalResultAttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.additional_result_attribute

AdditionalResultAttributeList: TypeAlias = list[
    "capo_kendra.types.additional_result_attribute.AdditionalResultAttribute"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AdditionalResultAttributeList:
    import capo_kendra.types.additional_result_attribute

    out: AdditionalResultAttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.additional_result_attribute._deserialize_aws_json_1_1(
                item
            )
        )
    return out
