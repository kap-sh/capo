"""Generated from Smithy shape ``com.amazonaws.resiliencehub#ComponentCompliancesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.app_component_compliance

ComponentCompliancesList: TypeAlias = list[
    "capo_resiliencehub.types.app_component_compliance.AppComponentCompliance"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ComponentCompliancesList:
    import capo_resiliencehub.types.app_component_compliance

    out: ComponentCompliancesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehub.types.app_component_compliance._deserialize_json(item)
        )
    return out
