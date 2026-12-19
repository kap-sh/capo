"""Generated from Smithy shape ``com.amazonaws.continuum#SignalPrecondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.artifact_text
    import capo_continuum.types.signal_basis


class SignalPrecondition(TypedDict, closed=True):
    value: NotRequired["bool"]
    """<p>The value.</p>"""
    basis: NotRequired["capo_continuum.types.signal_basis.SignalBasis"]
    """<p>The basis.</p>"""
    reason: NotRequired["capo_continuum.types.artifact_text.ArtifactText"]
    """<p>The reason.</p>"""
    missing_info: NotRequired["capo_continuum.types.artifact_text.ArtifactText"]
    """<p>The missing Info.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SignalPrecondition) -> dict:
    out: dict = {}
    if "value" in value:
        out["value"] = value["value"]
    if "basis" in value:
        import capo_continuum.types.signal_basis

        out["basis"] = capo_continuum.types.signal_basis.serialize_json(value["basis"])
    if "reason" in value:
        out["reason"] = value["reason"]
    if "missing_info" in value:
        out["missingInfo"] = value["missing_info"]
    return out


def deserialize_json(data: dict) -> SignalPrecondition:
    out: SignalPrecondition = {}  # type: ignore[typeddict-item]
    if data.get("value") is not None:
        out["value"] = data["value"]
    if data.get("basis") is not None:
        import capo_continuum.types.signal_basis

        out["basis"] = capo_continuum.types.signal_basis.deserialize_json(data["basis"])
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    if data.get("missingInfo") is not None:
        out["missing_info"] = data["missingInfo"]
    return out
