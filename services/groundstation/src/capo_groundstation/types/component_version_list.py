"""Generated from Smithy shape ``com.amazonaws.groundstation#ComponentVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_groundstation.types.component_version

ComponentVersionList: TypeAlias = list[
    "capo_groundstation.types.component_version.ComponentVersion"
]


# --- restJson1 ser/de ---
def serialize_json(value: ComponentVersionList) -> list:
    import capo_groundstation.types.component_version

    out: list = []
    for item in value:
        out.append(capo_groundstation.types.component_version.serialize_json(item))
    return out
