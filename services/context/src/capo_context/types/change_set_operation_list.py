"""Generated from Smithy shape ``com.amazonaws.context#ChangeSetOperationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.change_set_operation

ChangeSetOperationList: TypeAlias = list[
    "capo_context.types.change_set_operation.ChangeSetOperation"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ChangeSetOperationList) -> list:
    import capo_context.types.change_set_operation

    out: list = []
    for item in value:
        out.append(capo_context.types.change_set_operation._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> ChangeSetOperationList:
    import capo_context.types.change_set_operation

    out: ChangeSetOperationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.change_set_operation._deserialize_cbor(item))
    return out


def _redact_sensitive(value: ChangeSetOperationList) -> list[Any]:
    import capo_context.types.change_set_operation

    return [
        capo_context.types.change_set_operation._redact_sensitive(item)
        for item in value
    ]
