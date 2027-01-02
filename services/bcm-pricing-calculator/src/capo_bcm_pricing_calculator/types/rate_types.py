"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#RateTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.rate_type

RateTypes: TypeAlias = list["capo_bcm_pricing_calculator.types.rate_type.RateType"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RateTypes) -> list:
    import capo_bcm_pricing_calculator.types.rate_type

    out: list = []
    for item in value:
        out.append(
            capo_bcm_pricing_calculator.types.rate_type._serialize_aws_json_1_0(item)
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> RateTypes:
    import capo_bcm_pricing_calculator.types.rate_type

    out: RateTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_pricing_calculator.types.rate_type._deserialize_aws_json_1_0(item)
        )
    return out
