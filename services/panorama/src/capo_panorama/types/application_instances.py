"""Generated from Smithy shape ``com.amazonaws.panorama#ApplicationInstances``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_panorama.types.application_instance

ApplicationInstances: TypeAlias = list[
    "capo_panorama.types.application_instance.ApplicationInstance"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApplicationInstances:
    import capo_panorama.types.application_instance

    out: ApplicationInstances = []
    for item in data:
        if item is None:
            continue
        out.append(capo_panorama.types.application_instance._deserialize_json(item))
    return out
