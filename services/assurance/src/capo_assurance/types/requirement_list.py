"""Generated from Smithy shape ``com.amazonaws.assurance#RequirementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.requirement

RequirementList: TypeAlias = list["capo_assurance.types.requirement.Requirement"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RequirementList) -> list:
    import capo_assurance.types.requirement

    out: list = []
    for item in value:
        out.append(capo_assurance.types.requirement._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> RequirementList:
    import capo_assurance.types.requirement

    out: RequirementList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.requirement._deserialize_cbor(item))
    return out
