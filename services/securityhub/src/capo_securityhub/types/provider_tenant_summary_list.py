"""Generated from Smithy shape ``com.amazonaws.securityhub#ProviderTenantSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.provider_tenant_summary

ProviderTenantSummaryList: TypeAlias = list[
    "capo_securityhub.types.provider_tenant_summary.ProviderTenantSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: ProviderTenantSummaryList) -> list:
    import capo_securityhub.types.provider_tenant_summary

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.provider_tenant_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> ProviderTenantSummaryList:
    import capo_securityhub.types.provider_tenant_summary

    out: ProviderTenantSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.provider_tenant_summary.deserialize_json(item)
        )
    return out
