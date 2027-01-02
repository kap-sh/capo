"""Generated from Smithy shape ``com.amazonaws.athena#ApplicationDPUSizesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.application_dpu_sizes

ApplicationDPUSizesList: TypeAlias = list[
    "capo_athena.types.application_dpu_sizes.ApplicationDPUSizes"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApplicationDPUSizesList:
    import capo_athena.types.application_dpu_sizes

    out: ApplicationDPUSizesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.application_dpu_sizes._deserialize_json(item))
    return out
