"""Generated from Smithy shape ``com.amazonaws.assurance#PermissionSetAssignmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.permission_set_assignment

PermissionSetAssignmentList: TypeAlias = list[
    "capo_assurance.types.permission_set_assignment.PermissionSetAssignment"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PermissionSetAssignmentList) -> list:
    import capo_assurance.types.permission_set_assignment

    out: list = []
    for item in value:
        out.append(capo_assurance.types.permission_set_assignment.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> PermissionSetAssignmentList:
    import capo_assurance.types.permission_set_assignment

    out: PermissionSetAssignmentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_assurance.types.permission_set_assignment.deserialize_cbor(item)
        )
    return out
