"""Generated from Smithy shape ``com.amazonaws.glue#AdditionalPlanOptionsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.generic_string

AdditionalPlanOptionsMap: TypeAlias = dict[
    "capo_glue.types.generic_string.GenericString",
    "capo_glue.types.generic_string.GenericString",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: AdditionalPlanOptionsMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
