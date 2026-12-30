"""Generated from Smithy shape ``com.amazonaws.greengrassv2#ResolvedComponentVersionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrassv2.types.resolved_component_version

ResolvedComponentVersionsList: TypeAlias = list[
    "capo_greengrassv2.types.resolved_component_version.ResolvedComponentVersion"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ResolvedComponentVersionsList:
    import capo_greengrassv2.types.resolved_component_version

    out: ResolvedComponentVersionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_greengrassv2.types.resolved_component_version.deserialize_json(item)
        )
    return out
