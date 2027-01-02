"""Generated from Smithy shape ``com.amazonaws.securityhub#ProviderTenantSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.provider_tenant_summary

ProviderTenantSummaryList: TypeAlias = list[
    "capo_securityhub.types.provider_tenant_summary.ProviderTenantSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProviderTenantSummaryList:
    import capo_securityhub.types.provider_tenant_summary

    out: ProviderTenantSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.provider_tenant_summary._deserialize_json(item)
        )
    return out
