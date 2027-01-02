"""Generated from Smithy shape ``com.amazonaws.continuum#AssociatedEnvironments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.associated_environment

AssociatedEnvironments: TypeAlias = list[
    "capo_continuum.types.associated_environment.AssociatedEnvironment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssociatedEnvironments:
    import capo_continuum.types.associated_environment

    out: AssociatedEnvironments = []
    for item in data:
        if item is None:
            continue
        out.append(capo_continuum.types.associated_environment._deserialize_json(item))
    return out
