"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#FilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.filter_value

FilterValueList: TypeAlias = list[
    "capo_marketplace_agreement.types.filter_value.FilterValue"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FilterValueList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FilterValueList) -> list:
    return list(value)
