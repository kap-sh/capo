"""Generated from Smithy shape ``com.amazonaws.drs#ParticipatingResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.participating_resource

ParticipatingResources: TypeAlias = list[
    "capo_drs.types.participating_resource.ParticipatingResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ParticipatingResources:
    import capo_drs.types.participating_resource

    out: ParticipatingResources = []
    for item in data:
        if item is None:
            continue
        out.append(capo_drs.types.participating_resource._deserialize_json(item))
    return out
