"""Generated from Smithy shape ``com.amazonaws.eks#InsightCategorySpecificSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.addon_compatibility_details
    import capo_eks.types.deprecation_details


class InsightCategorySpecificSummary(TypedDict, closed=True):
    deprecation_details: NotRequired[
        "capo_eks.types.deprecation_details.DeprecationDetails"
    ]
    """<p>The summary information about deprecated resource usage for an insight check in the <code>UPGRADE_READINESS</code> category.</p>"""
    addon_compatibility_details: NotRequired[
        "capo_eks.types.addon_compatibility_details.AddonCompatibilityDetails"
    ]
    """<p>A list of <code>AddonCompatibilityDetail</code> objects for Amazon EKS add-ons.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InsightCategorySpecificSummary:
    out: InsightCategorySpecificSummary = {}  # type: ignore[typeddict-item]
    if data.get("deprecationDetails") is not None:
        import capo_eks.types.deprecation_details

        out["deprecation_details"] = (
            capo_eks.types.deprecation_details._deserialize_json(
                data["deprecationDetails"]
            )
        )
    if data.get("addonCompatibilityDetails") is not None:
        import capo_eks.types.addon_compatibility_details

        out["addon_compatibility_details"] = (
            capo_eks.types.addon_compatibility_details._deserialize_json(
                data["addonCompatibilityDetails"]
            )
        )
    return out
