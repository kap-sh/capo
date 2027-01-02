"""Generated from Smithy shape ``com.amazonaws.continuum#SignalAttackerGainsDimension``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.artifact_text
    import capo_continuum.types.signal_attacker_gains
    import capo_continuum.types.signal_basis


class SignalAttackerGainsDimension(TypedDict, closed=True):
    value: NotRequired["capo_continuum.types.signal_attacker_gains.SignalAttackerGains"]
    """<p>The value.</p>"""
    basis: NotRequired["capo_continuum.types.signal_basis.SignalBasis"]
    """<p>The basis.</p>"""
    reason: NotRequired["capo_continuum.types.artifact_text.ArtifactText"]
    """<p>The reason.</p>"""
    missing_info: NotRequired["capo_continuum.types.artifact_text.ArtifactText"]
    """<p>The missing Info.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SignalAttackerGainsDimension:
    out: SignalAttackerGainsDimension = {}  # type: ignore[typeddict-item]
    if data.get("value") is not None:
        import capo_continuum.types.signal_attacker_gains

        out["value"] = capo_continuum.types.signal_attacker_gains._deserialize_json(
            data["value"]
        )
    if data.get("basis") is not None:
        import capo_continuum.types.signal_basis

        out["basis"] = capo_continuum.types.signal_basis._deserialize_json(
            data["basis"]
        )
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    if data.get("missingInfo") is not None:
        out["missing_info"] = data["missingInfo"]
    return out
