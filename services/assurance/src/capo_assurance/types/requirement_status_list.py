"""Generated from Smithy shape ``com.amazonaws.assurance#RequirementStatusList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.requirement_status

RequirementStatusList: TypeAlias = list[
    "capo_assurance.types.requirement_status.RequirementStatus"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RequirementStatusList:
    import capo_assurance.types.requirement_status

    out: RequirementStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.requirement_status._deserialize_cbor(item))
    return out


def _redact_sensitive(value: RequirementStatusList) -> list[Any]:
    import capo_assurance.types.requirement_status

    return [
        capo_assurance.types.requirement_status._redact_sensitive(item)
        for item in value
    ]
