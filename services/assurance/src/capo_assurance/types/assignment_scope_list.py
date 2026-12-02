"""Generated from Smithy shape ``com.amazonaws.assurance#AssignmentScopeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.assignment_scope

AssignmentScopeList: TypeAlias = list[
    "capo_assurance.types.assignment_scope.AssignmentScope"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssignmentScopeList) -> list:
    import capo_assurance.types.assignment_scope

    out: list = []
    for item in value:
        out.append(capo_assurance.types.assignment_scope.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> AssignmentScopeList:
    import capo_assurance.types.assignment_scope

    out: AssignmentScopeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.assignment_scope.deserialize_cbor(item))
    return out
