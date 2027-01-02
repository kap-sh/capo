"""Generated from Smithy shape ``com.amazonaws.sagemaker#PartnerAppArguments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.non_empty_string256
    import capo_sagemaker.types.string1024

PartnerAppArguments: TypeAlias = dict[
    "capo_sagemaker.types.non_empty_string256.NonEmptyString256",
    "capo_sagemaker.types.string1024.String1024",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: PartnerAppArguments) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> PartnerAppArguments:
    out: PartnerAppArguments = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
