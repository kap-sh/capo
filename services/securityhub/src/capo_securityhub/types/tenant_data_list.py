"""Generated from Smithy shape ``com.amazonaws.securityhub#TenantDataList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.tenant_data_item

TenantDataList: TypeAlias = list[
    "capo_securityhub.types.tenant_data_item.TenantDataItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TenantDataList) -> list:
    import capo_securityhub.types.tenant_data_item

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.tenant_data_item._serialize_json(item))
    return out


def _deserialize_json(data: list) -> TenantDataList:
    import capo_securityhub.types.tenant_data_item

    out: TenantDataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.tenant_data_item._deserialize_json(item))
    return out


def _redact_sensitive(value: TenantDataList) -> list[Any]:
    import capo_securityhub.types.tenant_data_item

    return [
        capo_securityhub.types.tenant_data_item._redact_sensitive(item)
        for item in value
    ]
