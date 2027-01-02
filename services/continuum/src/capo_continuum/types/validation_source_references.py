"""Generated from Smithy shape ``com.amazonaws.continuum#ValidationSourceReferences``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.validation_source_reference

ValidationSourceReferences: TypeAlias = list[
    "capo_continuum.types.validation_source_reference.ValidationSourceReference"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ValidationSourceReferences:
    import capo_continuum.types.validation_source_reference

    out: ValidationSourceReferences = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_continuum.types.validation_source_reference._deserialize_json(item)
        )
    return out
