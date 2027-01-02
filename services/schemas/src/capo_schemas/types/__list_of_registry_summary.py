"""Generated from Smithy shape ``com.amazonaws.schemas#__listOfRegistrySummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_schemas.types.registry_summary

__listOfRegistrySummary: TypeAlias = list[
    "capo_schemas.types.registry_summary.RegistrySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfRegistrySummary:
    import capo_schemas.types.registry_summary

    out: __listOfRegistrySummary = []
    for item in data:
        if item is None:
            continue
        out.append(capo_schemas.types.registry_summary._deserialize_json(item))
    return out
