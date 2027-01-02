"""Generated from Smithy shape ``com.amazonaws.billingconductor#CreateTieringInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.create_free_tier_config
    import capo_billingconductor.types.custom_tiers_list


class CreateTieringInput(TypedDict, closed=True):
    free_tier: NotRequired[
        "capo_billingconductor.types.create_free_tier_config.CreateFreeTierConfig"
    ]
    """<p> The possible Amazon Web Services Free Tier configurations. </p>"""
    custom_tiers: NotRequired[
        "capo_billingconductor.types.custom_tiers_list.CustomTiersList"
    ]
    """<p> The set of custom tiers for the pricing rule. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateTieringInput) -> dict:
    out: dict = {}
    if "free_tier" in value:
        import capo_billingconductor.types.create_free_tier_config

        out["FreeTier"] = (
            capo_billingconductor.types.create_free_tier_config._serialize_json(
                value["free_tier"]
            )
        )
    if "custom_tiers" in value:
        import capo_billingconductor.types.custom_tiers_list

        out["CustomTiers"] = (
            capo_billingconductor.types.custom_tiers_list._serialize_json(
                value["custom_tiers"]
            )
        )
    return out
