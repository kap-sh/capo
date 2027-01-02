"""Generated from Smithy shape ``com.amazonaws.assurance#PermissionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.permission

PermissionsList: TypeAlias = list["capo_assurance.types.permission.Permission"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PermissionsList) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> PermissionsList:
    return [item for item in data if item is not None]
