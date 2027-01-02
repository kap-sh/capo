"""Generated from Smithy shape ``com.amazonaws.budgets#BudgetLimitDimension``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.budget_limit_dimension_key
    import capo_budgets.types.budget_limit_dimension_type


class BudgetLimitDimension(TypedDict, closed=True):
    type: "capo_budgets.types.budget_limit_dimension_type.BudgetLimitDimensionType"
    """<p>The type of the dimension. The only valid value is <code>DIMENSION</code>.</p>"""
    key: "capo_budgets.types.budget_limit_dimension_key.BudgetLimitDimensionKey"
    """<p>The key of the dimension. The key must be the same value as the budget's <code>SpendAttributions</code>. Valid values are the following:</p> <ul> <li> <p> <code>IDENTITY_CENTER_USER</code> – Applies separately to each IAM Identity Center user.</p> </li> <li> <p> <code>IAM_PRINCIPAL</code> – Applies separately to each IAM user or role.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BudgetLimitDimension) -> dict:
    out: dict = {}
    import capo_budgets.types.budget_limit_dimension_type

    out["Type"] = (
        capo_budgets.types.budget_limit_dimension_type._serialize_aws_json_1_1(
            value["type"]
        )
    )
    out["Key"] = value["key"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> BudgetLimitDimension:
    out: BudgetLimitDimension = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_budgets.types.budget_limit_dimension_type

        out["type"] = (
            capo_budgets.types.budget_limit_dimension_type._deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_budgets.types.budget_limit_dimension_type.BudgetLimitDimensionType",
            "",
        )
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    else:
        out["key"] = ""
    return out
