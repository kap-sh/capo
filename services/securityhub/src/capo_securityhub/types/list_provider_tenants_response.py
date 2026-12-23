"""Generated from Smithy shape ``com.amazonaws.securityhub#ListProviderTenantsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.next_token
    import capo_securityhub.types.provider_tenant_summary_list


class ListProviderTenantsResponse(TypedDict, closed=True):
    provider_tenants: NotRequired[
        "capo_securityhub.types.provider_tenant_summary_list.ProviderTenantSummaryList"
    ]
    """<p>The provider tenants in your account, as <code>ProviderTenantSummary</code> objects.</p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The pagination token to use to request the next page of results. Otherwise, this parameter is null.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListProviderTenantsResponse) -> dict:
    out: dict = {}
    if "provider_tenants" in value:
        import capo_securityhub.types.provider_tenant_summary_list

        out["ProviderTenants"] = (
            capo_securityhub.types.provider_tenant_summary_list.serialize_json(
                value["provider_tenants"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListProviderTenantsResponse:
    out: ListProviderTenantsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProviderTenants") is not None:
        import capo_securityhub.types.provider_tenant_summary_list

        out["provider_tenants"] = (
            capo_securityhub.types.provider_tenant_summary_list.deserialize_json(
                data["ProviderTenants"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
