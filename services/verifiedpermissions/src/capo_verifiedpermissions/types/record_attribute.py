"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#RecordAttribute``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_verifiedpermissions.types.attribute_value

RecordAttribute: TypeAlias = dict[
    "str", "capo_verifiedpermissions.types.attribute_value.AttributeValue"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(input_to_serialize: RecordAttribute) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_verifiedpermissions.types.attribute_value

        out[key] = (
            capo_verifiedpermissions.types.attribute_value._serialize_aws_json_1_0(
                value
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> RecordAttribute:
    out: RecordAttribute = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_verifiedpermissions.types.attribute_value

        out[key] = (
            capo_verifiedpermissions.types.attribute_value._deserialize_aws_json_1_0(
                value
            )
        )
    return out


def _redact_sensitive(value: RecordAttribute) -> dict[str, Any]:
    import capo_verifiedpermissions.types.attribute_value

    return {
        key: capo_verifiedpermissions.types.attribute_value._redact_sensitive(item)
        for key, item in value.items()
    }
