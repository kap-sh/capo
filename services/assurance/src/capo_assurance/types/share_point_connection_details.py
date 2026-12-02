"""Generated from Smithy shape ``com.amazonaws.assurance#SharePointConnectionDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.entra_tenant_id
    import capo_assurance.types.site_url
    import capo_assurance.types.site_url_list


class SharePointConnectionDetails(TypedDict, closed=True):
    tenant_id: "capo_assurance.types.entra_tenant_id.EntraTenantId"
    """<p>The ID of the Microsoft Entra tenant that the administrator approved access in.</p>"""
    site_url: NotRequired["capo_assurance.types.site_url.SiteUrl"]
    """<p>A site URL that the connection resolved. This field is empty if the connection didn't resolve a site URL.</p>"""
    sites: NotRequired["capo_assurance.types.site_url_list.SiteUrlList"]
    """<p>The URLs of the SharePoint sites that the connection can read.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SharePointConnectionDetails) -> dict:
    out: dict = {}
    out["tenantId"] = value["tenant_id"]
    if "site_url" in value:
        out["siteUrl"] = value["site_url"]
    if "sites" in value:
        import capo_assurance.types.site_url_list

        out["sites"] = capo_assurance.types.site_url_list.serialize_cbor(value["sites"])
    return out


def deserialize_cbor(data: dict) -> SharePointConnectionDetails:
    out: SharePointConnectionDetails = {}  # type: ignore[typeddict-item]
    if data.get("tenantId") is not None:
        out["tenant_id"] = data["tenantId"]
    else:
        out["tenant_id"] = ""
    if data.get("siteUrl") is not None:
        out["site_url"] = data["siteUrl"]
    if data.get("sites") is not None:
        import capo_assurance.types.site_url_list

        out["sites"] = capo_assurance.types.site_url_list.deserialize_cbor(
            data["sites"]
        )
    return out
