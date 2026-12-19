"""Generated from Smithy shape ``com.amazonaws.continuum#ValidationProofResultMaterial``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.validation_proof_result_change
    import capo_continuum.types.validation_proof_result_path
    import capo_continuum.types.validation_proof_result_text


class ValidationProofResultMaterial(TypedDict, closed=True):
    path: "capo_continuum.types.validation_proof_result_path.ValidationProofResultPath"
    """<p>Canonical workspace-relative path or sandbox /tmp/... path.</p>"""
    change: "capo_continuum.types.validation_proof_result_change.ValidationProofResultChange"
    """<p>Computed by comparing runtime reads, never selected by the agent.</p>"""
    before: NotRequired[
        "capo_continuum.types.validation_proof_result_text.ValidationProofResultText"
    ]
    """<p>Present iff the result existed before the gate. Empty text is a real zero-byte file. MODIFIED and DELETED require it. UNCHANGED has both contents present and equal, or both absent.</p>"""
    after: NotRequired[
        "capo_continuum.types.validation_proof_result_text.ValidationProofResultText"
    ]
    """<p>Present iff the result existed after the gate. Empty text is a real zero-byte file. CREATED and MODIFIED require it. UNCHANGED has both contents present and equal, or both absent.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ValidationProofResultMaterial) -> dict:
    out: dict = {}
    out["path"] = value["path"]
    import capo_continuum.types.validation_proof_result_change

    out["change"] = capo_continuum.types.validation_proof_result_change.serialize_json(
        value["change"]
    )
    if "before" in value:
        out["before"] = value["before"]
    if "after" in value:
        out["after"] = value["after"]
    return out


def deserialize_json(data: dict) -> ValidationProofResultMaterial:
    out: ValidationProofResultMaterial = {}  # type: ignore[typeddict-item]
    if data.get("path") is not None:
        out["path"] = data["path"]
    else:
        out["path"] = ""
    if data.get("change") is not None:
        import capo_continuum.types.validation_proof_result_change

        out["change"] = (
            capo_continuum.types.validation_proof_result_change.deserialize_json(
                data["change"]
            )
        )
    else:
        import typing

        out["change"] = typing.cast(
            "capo_continuum.types.validation_proof_result_change.ValidationProofResultChange",
            "",
        )
    if data.get("before") is not None:
        out["before"] = data["before"]
    if data.get("after") is not None:
        out["after"] = data["after"]
    return out
