"""Generated from Smithy shape ``com.amazonaws.amplify#BackendEnvironments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplify.types.backend_environment

BackendEnvironments: TypeAlias = list[
    "capo_amplify.types.backend_environment.BackendEnvironment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BackendEnvironments:
    import capo_amplify.types.backend_environment

    out: BackendEnvironments = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplify.types.backend_environment._deserialize_json(item))
    return out
