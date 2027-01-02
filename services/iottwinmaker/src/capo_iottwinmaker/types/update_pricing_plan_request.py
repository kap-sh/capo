"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#UpdatePricingPlanRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.pricing_bundles
    import capo_iottwinmaker.types.pricing_mode


class UpdatePricingPlanRequest(TypedDict, closed=True):
    pricing_mode: "capo_iottwinmaker.types.pricing_mode.PricingMode"
    """<p>The pricing mode.</p>"""
    bundle_names: NotRequired["capo_iottwinmaker.types.pricing_bundles.PricingBundles"]
    """<p>The bundle names.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatePricingPlanRequest) -> dict:
    out: dict = {}
    out["pricingMode"] = value["pricing_mode"]
    if "bundle_names" in value:
        import capo_iottwinmaker.types.pricing_bundles

        out["bundleNames"] = capo_iottwinmaker.types.pricing_bundles._serialize_json(
            value["bundle_names"]
        )
    return out
