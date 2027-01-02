"""Generated from Smithy shape ``com.amazonaws.costexplorer#CostCategorySplitChargeRulesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.cost_category_split_charge_rule

CostCategorySplitChargeRulesList: TypeAlias = list[
    "capo_cost_explorer.types.cost_category_split_charge_rule.CostCategorySplitChargeRule"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CostCategorySplitChargeRulesList) -> list:
    import capo_cost_explorer.types.cost_category_split_charge_rule

    out: list = []
    for item in value:
        out.append(
            capo_cost_explorer.types.cost_category_split_charge_rule._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> CostCategorySplitChargeRulesList:
    import capo_cost_explorer.types.cost_category_split_charge_rule

    out: CostCategorySplitChargeRulesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.cost_category_split_charge_rule._deserialize_aws_json_1_1(
                item
            )
        )
    return out
