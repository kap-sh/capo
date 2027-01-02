"""Generated from Smithy shape ``com.amazonaws.guardduty#ScanCriterion``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.scan_condition
    import capo_guardduty.types.scan_criterion_key

ScanCriterion: TypeAlias = dict[
    "capo_guardduty.types.scan_criterion_key.ScanCriterionKey",
    "capo_guardduty.types.scan_condition.ScanCondition",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ScanCriterion) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_guardduty.types.scan_condition
        import capo_guardduty.types.scan_criterion_key

        out[capo_guardduty.types.scan_criterion_key._serialize_json(key)] = (
            capo_guardduty.types.scan_condition._serialize_json(value)
        )
    return out


def _deserialize_json(data: dict) -> ScanCriterion:
    out: ScanCriterion = {}
    for key, value in data.items():
        import capo_guardduty.types.scan_criterion_key

        if value is None:
            continue
        import capo_guardduty.types.scan_condition

        out[capo_guardduty.types.scan_criterion_key._deserialize_json(key)] = (
            capo_guardduty.types.scan_condition._deserialize_json(value)
        )
    return out
