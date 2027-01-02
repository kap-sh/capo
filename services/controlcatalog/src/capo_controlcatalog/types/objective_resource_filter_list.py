"""Generated from Smithy shape ``com.amazonaws.controlcatalog#ObjectiveResourceFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controlcatalog.types.objective_resource_filter

ObjectiveResourceFilterList: TypeAlias = list[
    "capo_controlcatalog.types.objective_resource_filter.ObjectiveResourceFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ObjectiveResourceFilterList) -> list:
    import capo_controlcatalog.types.objective_resource_filter

    out: list = []
    for item in value:
        out.append(
            capo_controlcatalog.types.objective_resource_filter._serialize_json(item)
        )
    return out
