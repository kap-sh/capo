"""Generated from Smithy shape ``com.amazonaws.snowball#LongTermPricingIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_snowball.types.long_term_pricing_id

LongTermPricingIdList: TypeAlias = list[
    "capo_snowball.types.long_term_pricing_id.LongTermPricingId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LongTermPricingIdList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LongTermPricingIdList) -> list:
    return list(value)
