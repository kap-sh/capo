"""Generated from Smithy shape ``com.amazonaws.freetier#Expression``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_freetier.types.dimension_values
    import capo_freetier.types.expression
    import capo_freetier.types.expressions

Expression = TypedDict(
    "Expression",
    {
        "or": NotRequired["capo_freetier.types.expressions.Expressions"],
        "and": NotRequired["capo_freetier.types.expressions.Expressions"],
        "not": NotRequired["capo_freetier.types.expression.Expression"],
        "dimensions": NotRequired[
            "capo_freetier.types.dimension_values.DimensionValues"
        ],
    },
    closed=True,
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Expression) -> dict:
    out: dict = {}
    if "or" in value:
        import capo_freetier.types.expressions

        out["Or"] = capo_freetier.types.expressions._serialize_aws_json_1_0(value["or"])
    if "and" in value:
        import capo_freetier.types.expressions

        out["And"] = capo_freetier.types.expressions._serialize_aws_json_1_0(
            value["and"]
        )
    if "not" in value:
        import capo_freetier.types.expression

        out["Not"] = capo_freetier.types.expression._serialize_aws_json_1_0(
            value["not"]
        )
    if "dimensions" in value:
        import capo_freetier.types.dimension_values

        out["Dimensions"] = (
            capo_freetier.types.dimension_values._serialize_aws_json_1_0(
                value["dimensions"]
            )
        )
    return out
