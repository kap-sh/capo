"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#EntityList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_verifiedpermissions.types.entity_item

EntityList: TypeAlias = list["capo_verifiedpermissions.types.entity_item.EntityItem"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EntityList) -> list:
    import capo_verifiedpermissions.types.entity_item

    out: list = []
    for item in value:
        out.append(
            capo_verifiedpermissions.types.entity_item._serialize_aws_json_1_0(item)
        )
    return out


def _redact_sensitive(value: EntityList) -> list[Any]:
    import capo_verifiedpermissions.types.entity_item

    return [
        capo_verifiedpermissions.types.entity_item._redact_sensitive(item)
        for item in value
    ]
