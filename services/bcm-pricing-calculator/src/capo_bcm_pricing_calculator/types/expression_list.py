"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#ExpressionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.expression

ExpressionList: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.expression.Expression"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ExpressionList) -> list:
    import capo_bcm_pricing_calculator.types.expression

    out: list = []
    for item in value:
        out.append(
            capo_bcm_pricing_calculator.types.expression._serialize_aws_json_1_0(item)
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> ExpressionList:
    import capo_bcm_pricing_calculator.types.expression

    out: ExpressionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_pricing_calculator.types.expression._deserialize_aws_json_1_0(item)
        )
    return out
