"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#CedarTagSetAttribute``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_verifiedpermissions.types.cedar_tag_value

CedarTagSetAttribute: TypeAlias = list[
    "capo_verifiedpermissions.types.cedar_tag_value.CedarTagValue"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CedarTagSetAttribute) -> list:
    import capo_verifiedpermissions.types.cedar_tag_value

    out: list = []
    for item in value:
        out.append(
            capo_verifiedpermissions.types.cedar_tag_value._serialize_aws_json_1_0(item)
        )
    return out


def _redact_sensitive(value: CedarTagSetAttribute) -> list[Any]:
    import capo_verifiedpermissions.types.cedar_tag_value

    return [
        capo_verifiedpermissions.types.cedar_tag_value._redact_sensitive(item)
        for item in value
    ]
