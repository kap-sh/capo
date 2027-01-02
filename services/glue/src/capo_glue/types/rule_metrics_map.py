"""Generated from Smithy shape ``com.amazonaws.glue#RuleMetricsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.name_string
    import capo_glue.types.nullable_double

RuleMetricsMap: TypeAlias = dict[
    "capo_glue.types.name_string.NameString",
    "capo_glue.types.nullable_double.NullableDouble",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: RuleMetricsMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = (
            "NaN"
            if value != value
            else "Infinity"
            if value == float("inf")
            else "-Infinity"
            if value == float("-inf")
            else value
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> RuleMetricsMap:
    out: RuleMetricsMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = float(value)
    return out
