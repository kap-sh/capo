"""Generated from Smithy shape ``com.amazonaws.sesv2#TenantResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.tenant_resource

TenantResourceList: TypeAlias = list["capo_sesv2.types.tenant_resource.TenantResource"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TenantResourceList:
    import capo_sesv2.types.tenant_resource

    out: TenantResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sesv2.types.tenant_resource._deserialize_json(item))
    return out
