"""Generated from Smithy shape ``com.amazonaws.customerprofiles#RuleBasedMatchingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.attribute_types_selector
    import capo_customer_profiles.types.conflict_resolution
    import capo_customer_profiles.types.exporting_config
    import capo_customer_profiles.types.matching_rules
    import capo_customer_profiles.types.max_allowed_rule_level_for_matching
    import capo_customer_profiles.types.max_allowed_rule_level_for_merging
    import capo_customer_profiles.types.optional_boolean


class RuleBasedMatchingRequest(TypedDict, closed=True):
    enabled: "capo_customer_profiles.types.optional_boolean.optionalBoolean"
    """<p>The flag that enables the rule-based matching process of duplicate profiles.</p>"""
    matching_rules: NotRequired[
        "capo_customer_profiles.types.matching_rules.MatchingRules"
    ]
    """<p>Configures how the rule-based matching process should match profiles. You can have up to 15 <code>MatchingRule</code> in the <code>MatchingRules</code>.</p>"""
    max_allowed_rule_level_for_merging: NotRequired[
        "capo_customer_profiles.types.max_allowed_rule_level_for_merging.MaxAllowedRuleLevelForMerging"
    ]
    """<p> <a href="https://docs.aws.amazon.com/customerprofiles/latest/APIReference/API_MatchingRule.html">MatchingRule</a> </p>"""
    max_allowed_rule_level_for_matching: NotRequired[
        "capo_customer_profiles.types.max_allowed_rule_level_for_matching.MaxAllowedRuleLevelForMatching"
    ]
    """<p>Indicates the maximum allowed rule level.</p>"""
    attribute_types_selector: NotRequired[
        "capo_customer_profiles.types.attribute_types_selector.AttributeTypesSelector"
    ]
    """<p>Configures information about the <code>AttributeTypesSelector</code> where the rule-based identity resolution uses to match profiles.</p>"""
    conflict_resolution: NotRequired[
        "capo_customer_profiles.types.conflict_resolution.ConflictResolution"
    ]
    exporting_config: NotRequired[
        "capo_customer_profiles.types.exporting_config.ExportingConfig"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: RuleBasedMatchingRequest) -> dict:
    out: dict = {}
    out["Enabled"] = value["enabled"]
    if "matching_rules" in value:
        import capo_customer_profiles.types.matching_rules

        out["MatchingRules"] = (
            capo_customer_profiles.types.matching_rules._serialize_json(
                value["matching_rules"]
            )
        )
    if "max_allowed_rule_level_for_merging" in value:
        out["MaxAllowedRuleLevelForMerging"] = value[
            "max_allowed_rule_level_for_merging"
        ]
    if "max_allowed_rule_level_for_matching" in value:
        out["MaxAllowedRuleLevelForMatching"] = value[
            "max_allowed_rule_level_for_matching"
        ]
    if "attribute_types_selector" in value:
        import capo_customer_profiles.types.attribute_types_selector

        out["AttributeTypesSelector"] = (
            capo_customer_profiles.types.attribute_types_selector._serialize_json(
                value["attribute_types_selector"]
            )
        )
    if "conflict_resolution" in value:
        import capo_customer_profiles.types.conflict_resolution

        out["ConflictResolution"] = (
            capo_customer_profiles.types.conflict_resolution._serialize_json(
                value["conflict_resolution"]
            )
        )
    if "exporting_config" in value:
        import capo_customer_profiles.types.exporting_config

        out["ExportingConfig"] = (
            capo_customer_profiles.types.exporting_config._serialize_json(
                value["exporting_config"]
            )
        )
    return out
