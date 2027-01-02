"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#ActionIdentifierList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_verifiedpermissions.types.action_identifier

ActionIdentifierList: TypeAlias = list[
    "capo_verifiedpermissions.types.action_identifier.ActionIdentifier"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ActionIdentifierList:
    import capo_verifiedpermissions.types.action_identifier

    out: ActionIdentifierList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_verifiedpermissions.types.action_identifier._deserialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: ActionIdentifierList) -> list[Any]:
    import capo_verifiedpermissions.types.action_identifier

    return [
        capo_verifiedpermissions.types.action_identifier._redact_sensitive(item)
        for item in value
    ]
