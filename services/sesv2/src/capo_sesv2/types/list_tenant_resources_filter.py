"""Generated from Smithy shape ``com.amazonaws.sesv2#ListTenantResourcesFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.list_tenant_resources_filter_key
    import capo_sesv2.types.list_tenant_resources_filter_value

ListTenantResourcesFilter: TypeAlias = dict[
    "capo_sesv2.types.list_tenant_resources_filter_key.ListTenantResourcesFilterKey",
    "capo_sesv2.types.list_tenant_resources_filter_value.ListTenantResourcesFilterValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ListTenantResourcesFilter) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_sesv2.types.list_tenant_resources_filter_key

        out[capo_sesv2.types.list_tenant_resources_filter_key._serialize_json(key)] = (
            value
        )
    return out
