"""Generated from Smithy shape ``com.amazonaws.continuum#ValidationProofResultMaterials``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.validation_proof_result_material

ValidationProofResultMaterials: TypeAlias = list[
    "capo_continuum.types.validation_proof_result_material.ValidationProofResultMaterial"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ValidationProofResultMaterials:
    import capo_continuum.types.validation_proof_result_material

    out: ValidationProofResultMaterials = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_continuum.types.validation_proof_result_material._deserialize_json(
                item
            )
        )
    return out
