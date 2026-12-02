"""Generated from Smithy shape ``com.amazonaws.budgets#SpendAttributions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_budgets.types.spend_attribution

SpendAttributions: TypeAlias = list[
    "capo_budgets.types.spend_attribution.SpendAttribution"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SpendAttributions) -> list:
    import capo_budgets.types.spend_attribution

    out: list = []
    for item in value:
        out.append(capo_budgets.types.spend_attribution.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> SpendAttributions:
    import capo_budgets.types.spend_attribution

    out: SpendAttributions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_budgets.types.spend_attribution.deserialize_aws_json_1_1(item))
    return out
