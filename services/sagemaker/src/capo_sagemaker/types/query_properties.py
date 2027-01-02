"""Generated from Smithy shape ``com.amazonaws.sagemaker#QueryProperties``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.string256

QueryProperties: TypeAlias = dict[
    "capo_sagemaker.types.string256.String256",
    "capo_sagemaker.types.string256.String256",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: QueryProperties) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
