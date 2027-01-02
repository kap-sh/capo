"""Generated from Smithy shape ``com.amazonaws.budgets#BudgetLimitDimensionType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of a budget limit dimension.</p>"""
BudgetLimitDimensionType: TypeAlias = Literal["DIMENSION",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BudgetLimitDimensionType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> BudgetLimitDimensionType:
    return cast(BudgetLimitDimensionType, data)
