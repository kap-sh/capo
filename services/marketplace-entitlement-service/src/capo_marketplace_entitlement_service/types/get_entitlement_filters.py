"""Generated from Smithy shape ``com.amazonaws.marketplaceentitlementservice#GetEntitlementFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_entitlement_service.types.filter_value_list
    import capo_marketplace_entitlement_service.types.get_entitlement_filter_name

GetEntitlementFilters: TypeAlias = dict[
    "capo_marketplace_entitlement_service.types.get_entitlement_filter_name.GetEntitlementFilterName",
    "capo_marketplace_entitlement_service.types.filter_value_list.FilterValueList",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: GetEntitlementFilters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_marketplace_entitlement_service.types.filter_value_list
        import capo_marketplace_entitlement_service.types.get_entitlement_filter_name

        out[
            capo_marketplace_entitlement_service.types.get_entitlement_filter_name._serialize_aws_json_1_1(
                key
            )
        ] = capo_marketplace_entitlement_service.types.filter_value_list._serialize_aws_json_1_1(
            value
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(input_to_serialize: GetEntitlementFilters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_marketplace_entitlement_service.types.filter_value_list
        import capo_marketplace_entitlement_service.types.get_entitlement_filter_name

        out[
            capo_marketplace_entitlement_service.types.get_entitlement_filter_name._serialize_cbor(
                key
            )
        ] = capo_marketplace_entitlement_service.types.filter_value_list._serialize_cbor(
            value
        )
    return out
