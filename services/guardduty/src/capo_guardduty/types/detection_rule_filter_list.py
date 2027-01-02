"""Generated from Smithy shape ``com.amazonaws.guardduty#DetectionRuleFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.detection_rule_filter

DetectionRuleFilterList: TypeAlias = list[
    "capo_guardduty.types.detection_rule_filter.DetectionRuleFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DetectionRuleFilterList) -> list:
    import capo_guardduty.types.detection_rule_filter

    out: list = []
    for item in value:
        out.append(capo_guardduty.types.detection_rule_filter._serialize_json(item))
    return out
