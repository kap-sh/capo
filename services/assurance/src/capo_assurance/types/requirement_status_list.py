"""Generated from Smithy shape ``com.amazonaws.assurance#RequirementStatusList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.requirement_status

RequirementStatusList: TypeAlias = list[
    "capo_assurance.types.requirement_status.RequirementStatus"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RequirementStatusList) -> list:
    import capo_assurance.types.requirement_status

    out: list = []
    for item in value:
        out.append(capo_assurance.types.requirement_status.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> RequirementStatusList:
    import capo_assurance.types.requirement_status

    out: RequirementStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.requirement_status.deserialize_cbor(item))
    return out


def redact_sensitive(value: RequirementStatusList) -> list[Any]:
    import capo_assurance.types.requirement_status

    return [
        capo_assurance.types.requirement_status.redact_sensitive(item) for item in value
    ]
