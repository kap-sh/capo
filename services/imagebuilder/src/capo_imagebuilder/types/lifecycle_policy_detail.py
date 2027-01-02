"""Generated from Smithy shape ``com.amazonaws.imagebuilder#LifecyclePolicyDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_imagebuilder.errors import DeserializationError

if TYPE_CHECKING:
    import capo_imagebuilder.types.lifecycle_policy_detail_action
    import capo_imagebuilder.types.lifecycle_policy_detail_exclusion_rules
    import capo_imagebuilder.types.lifecycle_policy_detail_filter


class LifecyclePolicyDetail(TypedDict, closed=True):
    action: "capo_imagebuilder.types.lifecycle_policy_detail_action.LifecyclePolicyDetailAction"
    """<p>Configuration details for the policy action.</p>"""
    filter: "capo_imagebuilder.types.lifecycle_policy_detail_filter.LifecyclePolicyDetailFilter"
    """<p>Specifies the resources that the lifecycle policy applies to.</p>"""
    exclusion_rules: NotRequired[
        "capo_imagebuilder.types.lifecycle_policy_detail_exclusion_rules.LifecyclePolicyDetailExclusionRules"
    ]
    """<p>Additional rules to specify resources that should be exempt from policy actions.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LifecyclePolicyDetail) -> dict:
    out: dict = {}
    import capo_imagebuilder.types.lifecycle_policy_detail_action

    out["action"] = (
        capo_imagebuilder.types.lifecycle_policy_detail_action._serialize_json(
            value["action"]
        )
    )
    import capo_imagebuilder.types.lifecycle_policy_detail_filter

    out["filter"] = (
        capo_imagebuilder.types.lifecycle_policy_detail_filter._serialize_json(
            value["filter"]
        )
    )
    if "exclusion_rules" in value:
        import capo_imagebuilder.types.lifecycle_policy_detail_exclusion_rules

        out["exclusionRules"] = (
            capo_imagebuilder.types.lifecycle_policy_detail_exclusion_rules._serialize_json(
                value["exclusion_rules"]
            )
        )
    return out


def _deserialize_json(data: dict) -> LifecyclePolicyDetail:
    out: LifecyclePolicyDetail = {}  # type: ignore[typeddict-item]
    if data.get("action") is not None:
        import capo_imagebuilder.types.lifecycle_policy_detail_action

        out["action"] = (
            capo_imagebuilder.types.lifecycle_policy_detail_action._deserialize_json(
                data["action"]
            )
        )
    else:
        raise DeserializationError("LifecyclePolicyDetail.action required")
    if data.get("filter") is not None:
        import capo_imagebuilder.types.lifecycle_policy_detail_filter

        out["filter"] = (
            capo_imagebuilder.types.lifecycle_policy_detail_filter._deserialize_json(
                data["filter"]
            )
        )
    else:
        raise DeserializationError("LifecyclePolicyDetail.filter required")
    if data.get("exclusionRules") is not None:
        import capo_imagebuilder.types.lifecycle_policy_detail_exclusion_rules

        out["exclusion_rules"] = (
            capo_imagebuilder.types.lifecycle_policy_detail_exclusion_rules._deserialize_json(
                data["exclusionRules"]
            )
        )
    return out
