"""Generated from Smithy shape ``com.amazonaws.assurance#AssignmentScopeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.assignment_scope

AssignmentScopeList: TypeAlias = list[
    "capo_assurance.types.assignment_scope.AssignmentScope"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AssignmentScopeList) -> list:
    import capo_assurance.types.assignment_scope

    out: list = []
    for item in value:
        out.append(capo_assurance.types.assignment_scope._serialize_cbor(item))
    return out
