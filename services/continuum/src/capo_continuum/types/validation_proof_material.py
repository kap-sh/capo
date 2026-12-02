"""Generated from Smithy shape ``com.amazonaws.continuum#ValidationProofMaterial``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.validation_proof_material_text
    import capo_continuum.types.validation_proof_path


class ValidationProofMaterial(TypedDict, closed=True):
    content: "capo_continuum.types.validation_proof_material_text.ValidationProofMaterialText"
    """Pre-gate file text, including whitespace-only files, or the actual command for command-only."""
    path: NotRequired["capo_continuum.types.validation_proof_path.ValidationProofPath"]
    """Where the file lived, relative to the validation workspace root, e.g. ".scanner/harness/ctxmod.py". Absent on command-only entries or when not recorded."""


# --- restJson1 ser/de ---
def serialize_json(value: ValidationProofMaterial) -> dict:
    out: dict = {}
    out["content"] = value["content"]
    if "path" in value:
        out["path"] = value["path"]
    return out


def deserialize_json(data: dict) -> ValidationProofMaterial:
    out: ValidationProofMaterial = {}  # type: ignore[typeddict-item]
    if data.get("content") is not None:
        out["content"] = data["content"]
    else:
        out["content"] = ""
    if data.get("path") is not None:
        out["path"] = data["path"]
    return out
