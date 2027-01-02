"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ResourceStateUpdateExclusionRules``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.lifecycle_policy_detail_exclusion_rules_amis


class ResourceStateUpdateExclusionRules(TypedDict, closed=True):
    amis: NotRequired[
        "capo_imagebuilder.types.lifecycle_policy_detail_exclusion_rules_amis.LifecyclePolicyDetailExclusionRulesAmis"
    ]
    """<p>Defines criteria for AMIs that Image Builder should exclude from the resource state update.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceStateUpdateExclusionRules) -> dict:
    out: dict = {}
    if "amis" in value:
        import capo_imagebuilder.types.lifecycle_policy_detail_exclusion_rules_amis

        out["amis"] = (
            capo_imagebuilder.types.lifecycle_policy_detail_exclusion_rules_amis._serialize_json(
                value["amis"]
            )
        )
    return out
