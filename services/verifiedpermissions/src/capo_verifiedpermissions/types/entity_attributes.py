"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#EntityAttributes``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_verifiedpermissions.types.attribute_value

EntityAttributes: TypeAlias = dict[
    "str", "capo_verifiedpermissions.types.attribute_value.AttributeValue"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(input_to_serialize: EntityAttributes) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_verifiedpermissions.types.attribute_value

        out[key] = (
            capo_verifiedpermissions.types.attribute_value._serialize_aws_json_1_0(
                value
            )
        )
    return out


def _redact_sensitive(value: EntityAttributes) -> dict[str, Any]:
    import capo_verifiedpermissions.types.attribute_value

    return {
        key: capo_verifiedpermissions.types.attribute_value._redact_sensitive(item)
        for key, item in value.items()
    }
