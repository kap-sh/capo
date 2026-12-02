"""Generated from Smithy shape ``com.amazonaws.athena#ApplicationDPUSizesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.application_dpu_sizes

ApplicationDPUSizesList: TypeAlias = list[
    "capo_athena.types.application_dpu_sizes.ApplicationDPUSizes"
]


# --- restJson1 ser/de ---
def serialize_json(value: ApplicationDPUSizesList) -> list:
    import capo_athena.types.application_dpu_sizes

    out: list = []
    for item in value:
        out.append(capo_athena.types.application_dpu_sizes.serialize_json(item))
    return out


def deserialize_json(data: list) -> ApplicationDPUSizesList:
    import capo_athena.types.application_dpu_sizes

    out: ApplicationDPUSizesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.application_dpu_sizes.deserialize_json(item))
    return out
