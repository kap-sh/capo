"""Generated from Smithy shape ``com.amazonaws.wafv2#PhoneNumberFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.phone_number_field

PhoneNumberFields: TypeAlias = list[
    "capo_wafv2.types.phone_number_field.PhoneNumberField"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PhoneNumberFields) -> list:
    import capo_wafv2.types.phone_number_field

    out: list = []
    for item in value:
        out.append(capo_wafv2.types.phone_number_field._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> PhoneNumberFields:
    import capo_wafv2.types.phone_number_field

    out: PhoneNumberFields = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.phone_number_field._deserialize_aws_json_1_1(item))
    return out
