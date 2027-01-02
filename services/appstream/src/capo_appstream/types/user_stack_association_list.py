"""Generated from Smithy shape ``com.amazonaws.appstream#UserStackAssociationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.user_stack_association

UserStackAssociationList: TypeAlias = list[
    "capo_appstream.types.user_stack_association.UserStackAssociation"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UserStackAssociationList) -> list:
    import capo_appstream.types.user_stack_association

    out: list = []
    for item in value:
        out.append(
            capo_appstream.types.user_stack_association._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> UserStackAssociationList:
    import capo_appstream.types.user_stack_association

    out: UserStackAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appstream.types.user_stack_association._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UserStackAssociationList) -> list:
    import capo_appstream.types.user_stack_association

    out: list = []
    for item in value:
        out.append(capo_appstream.types.user_stack_association._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> UserStackAssociationList:
    import capo_appstream.types.user_stack_association

    out: UserStackAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.user_stack_association._deserialize_cbor(item))
    return out


def _redact_sensitive(value: UserStackAssociationList) -> list[Any]:
    import capo_appstream.types.user_stack_association

    return [
        capo_appstream.types.user_stack_association._redact_sensitive(item)
        for item in value
    ]
