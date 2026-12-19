"""Generated from Smithy shape ``com.amazonaws.continuum#ValidationProofCode``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.validation_proof_command
    import capo_continuum.types.validation_proof_materials
    import capo_continuum.types.validation_proof_working_directory


class ValidationProofCode(TypedDict, closed=True):
    proof_code: (
        "capo_continuum.types.validation_proof_materials.ValidationProofMaterials"
    )
    """<p>The proof Code.</p>"""
    command: NotRequired[
        "capo_continuum.types.validation_proof_command.ValidationProofCommand"
    ]
    """<p>Exact command the existing gate ran. Absent: invocation was not recorded.</p>"""
    working_directory: NotRequired[
        "capo_continuum.types.validation_proof_working_directory.ValidationProofWorkingDirectory"
    ]
    """<p>Repository-relative gate directory; a single dot means root. Absent: not recorded.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ValidationProofCode) -> dict:
    out: dict = {}
    import capo_continuum.types.validation_proof_materials

    out["proofCode"] = capo_continuum.types.validation_proof_materials.serialize_json(
        value["proof_code"]
    )
    if "command" in value:
        out["command"] = value["command"]
    if "working_directory" in value:
        out["workingDirectory"] = value["working_directory"]
    return out


def deserialize_json(data: dict) -> ValidationProofCode:
    out: ValidationProofCode = {}  # type: ignore[typeddict-item]
    if data.get("proofCode") is not None:
        import capo_continuum.types.validation_proof_materials

        out["proof_code"] = (
            capo_continuum.types.validation_proof_materials.deserialize_json(
                data["proofCode"]
            )
        )
    else:
        out["proof_code"] = []
    if data.get("command") is not None:
        out["command"] = data["command"]
    if data.get("workingDirectory") is not None:
        out["working_directory"] = data["workingDirectory"]
    return out
