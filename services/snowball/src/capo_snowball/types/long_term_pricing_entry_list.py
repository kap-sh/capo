"""Generated from Smithy shape ``com.amazonaws.snowball#LongTermPricingEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_snowball.types.long_term_pricing_list_entry

LongTermPricingEntryList: TypeAlias = list[
    "capo_snowball.types.long_term_pricing_list_entry.LongTermPricingListEntry"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LongTermPricingEntryList:
    import capo_snowball.types.long_term_pricing_list_entry

    out: LongTermPricingEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_snowball.types.long_term_pricing_list_entry._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> LongTermPricingEntryList:
    import capo_snowball.types.long_term_pricing_list_entry

    out: LongTermPricingEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_snowball.types.long_term_pricing_list_entry._deserialize_cbor(item)
        )
    return out
