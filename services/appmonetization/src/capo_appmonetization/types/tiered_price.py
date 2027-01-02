"""Generated from Smithy shape ``com.amazonaws.appmonetization#TieredPrice``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.tier_band_list
    import capo_appmonetization.types.tier_semantics


class TieredPrice(TypedDict, closed=True):
    semantics: "capo_appmonetization.types.tier_semantics.TierSemantics"
    """Whether the bands price graduated (each band's units at its own rate, summed) or volume (all charged units at the rate of the band reached)."""
    tiers: "capo_appmonetization.types.tier_band_list.TierBandList"
    """The ordered price bands, from lowest units to highest. Uses the same TierBand shape (firstUnit/lastUnit/unitPrice) as tiered overage bands."""


# --- restJson1 ser/de ---
def _serialize_json(value: TieredPrice) -> dict:
    out: dict = {}
    import capo_appmonetization.types.tier_semantics

    out["semantics"] = capo_appmonetization.types.tier_semantics._serialize_json(
        value["semantics"]
    )
    import capo_appmonetization.types.tier_band_list

    out["tiers"] = capo_appmonetization.types.tier_band_list._serialize_json(
        value["tiers"]
    )
    return out


def _deserialize_json(data: dict) -> TieredPrice:
    out: TieredPrice = {}  # type: ignore[typeddict-item]
    if data.get("semantics") is not None:
        import capo_appmonetization.types.tier_semantics

        out["semantics"] = capo_appmonetization.types.tier_semantics._deserialize_json(
            data["semantics"]
        )
    else:
        import typing

        out["semantics"] = typing.cast(
            "capo_appmonetization.types.tier_semantics.TierSemantics", ""
        )
    if data.get("tiers") is not None:
        import capo_appmonetization.types.tier_band_list

        out["tiers"] = capo_appmonetization.types.tier_band_list._deserialize_json(
            data["tiers"]
        )
    else:
        out["tiers"] = []
    return out
