"""Generated from Smithy shape ``com.amazonaws.assurance#AssignmentIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.assignment_id

AssignmentIdList: TypeAlias = list["capo_assurance.types.assignment_id.AssignmentId"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssignmentIdList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> AssignmentIdList:
    return [item for item in data if item is not None]
