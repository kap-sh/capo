"""Generated from Smithy shape ``com.amazonaws.wafv2#AddressFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.address_field

AddressFields: TypeAlias = list["capo_wafv2.types.address_field.AddressField"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AddressFields) -> list:
    import capo_wafv2.types.address_field

    out: list = []
    for item in value:
        out.append(capo_wafv2.types.address_field._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> AddressFields:
    import capo_wafv2.types.address_field

    out: AddressFields = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.address_field._deserialize_aws_json_1_1(item))
    return out
