"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CreateDomainAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.custom_domain_name
    import capo_amplifygen3.types.dns_management_type
    import capo_amplifygen3.types.routing
    import capo_amplifygen3.types.tag_map


class CreateDomainAssociationRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    domain_name: "capo_amplifygen3.types.custom_domain_name.CustomDomainName"
    """<p>The fully qualified domain name.</p>"""
    routing: "capo_amplifygen3.types.routing.Routing"
    """<p>The routing configuration for the domain.</p>"""
    dns_management_type: "capo_amplifygen3.types.dns_management_type.DnsManagementType"
    """<p>How DNS records for the domain are managed.</p>"""
    tags: NotRequired["capo_amplifygen3.types.tag_map.TagMap"]
    """<p>The tags to apply to the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDomainAssociationRequest) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    import capo_amplifygen3.types.routing

    out["Routing"] = capo_amplifygen3.types.routing._serialize_json(value["routing"])
    import capo_amplifygen3.types.dns_management_type

    out["DnsManagementType"] = (
        capo_amplifygen3.types.dns_management_type._serialize_json(
            value["dns_management_type"]
        )
    )
    if "tags" in value:
        import capo_amplifygen3.types.tag_map

        out["Tags"] = capo_amplifygen3.types.tag_map._serialize_json(value["tags"])
    return out
