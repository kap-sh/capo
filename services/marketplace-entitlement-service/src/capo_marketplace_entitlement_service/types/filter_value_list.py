"""Generated from Smithy shape ``com.amazonaws.marketplaceentitlementservice#FilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_entitlement_service.types.filter_value

FilterValueList: TypeAlias = list[
    "capo_marketplace_entitlement_service.types.filter_value.FilterValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FilterValueList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FilterValueList) -> list:
    return list(value)
