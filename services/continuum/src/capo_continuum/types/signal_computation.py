"""Generated from Smithy shape ``com.amazonaws.continuum#SignalComputation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.signal_band


class SignalComputation(TypedDict, closed=True):
    likelihood_band: NotRequired["capo_continuum.types.signal_band.SignalBand"]
    """<p>The likelihood Band.</p>"""
    impact_band: NotRequired["capo_continuum.types.signal_band.SignalBand"]
    """<p>The impact Band.</p>"""
    barriers: NotRequired["int"]
    """<p>The barriers.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SignalComputation:
    out: SignalComputation = {}  # type: ignore[typeddict-item]
    if data.get("likelihoodBand") is not None:
        import capo_continuum.types.signal_band

        out["likelihood_band"] = capo_continuum.types.signal_band._deserialize_json(
            data["likelihoodBand"]
        )
    if data.get("impactBand") is not None:
        import capo_continuum.types.signal_band

        out["impact_band"] = capo_continuum.types.signal_band._deserialize_json(
            data["impactBand"]
        )
    if data.get("barriers") is not None:
        out["barriers"] = data["barriers"]
    return out
