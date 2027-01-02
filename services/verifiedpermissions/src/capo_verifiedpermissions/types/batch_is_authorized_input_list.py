"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#BatchIsAuthorizedInputList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_verifiedpermissions.types.batch_is_authorized_input_item

BatchIsAuthorizedInputList: TypeAlias = list[
    "capo_verifiedpermissions.types.batch_is_authorized_input_item.BatchIsAuthorizedInputItem"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BatchIsAuthorizedInputList) -> list:
    import capo_verifiedpermissions.types.batch_is_authorized_input_item

    out: list = []
    for item in value:
        out.append(
            capo_verifiedpermissions.types.batch_is_authorized_input_item._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: BatchIsAuthorizedInputList) -> list[Any]:
    import capo_verifiedpermissions.types.batch_is_authorized_input_item

    return [
        capo_verifiedpermissions.types.batch_is_authorized_input_item._redact_sensitive(
            item
        )
        for item in value
    ]
