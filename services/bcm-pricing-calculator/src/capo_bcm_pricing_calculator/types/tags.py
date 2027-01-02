"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#Tags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.resource_tag_key
    import capo_bcm_pricing_calculator.types.resource_tag_value

Tags: TypeAlias = dict[
    "capo_bcm_pricing_calculator.types.resource_tag_key.ResourceTagKey",
    "capo_bcm_pricing_calculator.types.resource_tag_value.ResourceTagValue",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(input_to_serialize: Tags) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_0(data: dict) -> Tags:
    out: Tags = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
