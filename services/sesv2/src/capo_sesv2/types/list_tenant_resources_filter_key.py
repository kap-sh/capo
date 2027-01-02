"""Generated from Smithy shape ``com.amazonaws.sesv2#ListTenantResourcesFilterKey``."""

from typing import Literal, TypeAlias

"""<p>The key used to filter tenant resources. Currently, the only supported filter key is <code>RESOURCE_TYPE</code>.</p>"""
ListTenantResourcesFilterKey: TypeAlias = Literal["RESOURCE_TYPE",]


# --- restJson1 ser/de ---
def _serialize_json(value: ListTenantResourcesFilterKey) -> str:
    return value
