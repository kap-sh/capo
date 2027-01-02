"""Generated from Smithy shape ``com.amazonaws.assurance#SharePointConnectionConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.entra_tenant_id
    import capo_assurance.types.site_url_list


class SharePointConnectionConfig(TypedDict, closed=True):
    tenant_id: NotRequired["capo_assurance.types.entra_tenant_id.EntraTenantId"]
    """<p>The ID of the Microsoft Entra tenant, in globally unique identifier (GUID) format. If you specify it, your administrator approves access in one visit to Microsoft. If you omit it, your administrator approves access in two visits.</p>"""
    sites: "capo_assurance.types.site_url_list.SiteUrlList"
    """<p>The URLs of the SharePoint sites that the connection can read, from 1 to 50. Ask a SharePoint administrator to grant the AWS Assurance application read access to each site. The connection can't discover which sites your administrator granted, so list each one here.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SharePointConnectionConfig) -> dict:
    out: dict = {}
    if "tenant_id" in value:
        out["tenantId"] = value["tenant_id"]
    import capo_assurance.types.site_url_list

    out["sites"] = capo_assurance.types.site_url_list._serialize_cbor(value["sites"])
    return out
