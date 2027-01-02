"""Generated from Smithy shape ``com.amazonaws.guardduty#InvestigationCriterion``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.investigation_filter_condition
    import capo_guardduty.types.investigation_filter_criterion_key

InvestigationCriterion: TypeAlias = dict[
    "capo_guardduty.types.investigation_filter_criterion_key.InvestigationFilterCriterionKey",
    "capo_guardduty.types.investigation_filter_condition.InvestigationFilterCondition",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: InvestigationCriterion) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_guardduty.types.investigation_filter_condition
        import capo_guardduty.types.investigation_filter_criterion_key

        out[
            capo_guardduty.types.investigation_filter_criterion_key._serialize_json(key)
        ] = capo_guardduty.types.investigation_filter_condition._serialize_json(value)
    return out
