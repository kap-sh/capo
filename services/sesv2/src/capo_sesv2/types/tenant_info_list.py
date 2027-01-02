"""Generated from Smithy shape ``com.amazonaws.sesv2#TenantInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.tenant_info

TenantInfoList: TypeAlias = list["capo_sesv2.types.tenant_info.TenantInfo"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TenantInfoList:
    import capo_sesv2.types.tenant_info

    out: TenantInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sesv2.types.tenant_info._deserialize_json(item))
    return out
