"""Generated from Smithy shape ``com.amazonaws.serverlessapplicationrepository#__listOfCapability``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_serverlessapplicationrepository.types.capability

__listOfCapability: TypeAlias = list[
    "capo_serverlessapplicationrepository.types.capability.Capability"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfCapability:
    import capo_serverlessapplicationrepository.types.capability

    out: __listOfCapability = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_serverlessapplicationrepository.types.capability._deserialize_json(
                item
            )
        )
    return out
