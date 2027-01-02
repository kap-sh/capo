"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CreateDomainAccessGrantForOrganizationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.client_token
    import capo_cloudwatchomni.types.domain_id
    import capo_cloudwatchomni.types.organization_access_grant_principal
    import capo_cloudwatchomni.types.organization_grant_permission
    import capo_cloudwatchomni.types.tag_map


class CreateDomainAccessGrantForOrganizationInput(TypedDict, closed=True):
    domain_id: "capo_cloudwatchomni.types.domain_id.DomainId"
    """The ID of the organization domain to create the grant on."""
    name: "str"
    """A name that identifies the access grant."""
    principal: "capo_cloudwatchomni.types.organization_access_grant_principal.OrganizationAccessGrantPrincipal"
    """The principal receiving the grant."""
    permission: "capo_cloudwatchomni.types.organization_grant_permission.OrganizationGrantPermission"
    """The permission to grant."""
    tags: NotRequired["capo_cloudwatchomni.types.tag_map.TagMap"]
    """The tags to associate with the access grant."""
    client_token: NotRequired["capo_cloudwatchomni.types.client_token.ClientToken"]
    """Idempotency token for safe retries. Repeated requests with the same token return the original result instead of creating a duplicate."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateDomainAccessGrantForOrganizationInput) -> dict:
    out: dict = {}
    out["domainId"] = value["domain_id"]
    out["name"] = value["name"]
    import capo_cloudwatchomni.types.organization_access_grant_principal

    out["principal"] = (
        capo_cloudwatchomni.types.organization_access_grant_principal._serialize_cbor(
            value["principal"]
        )
    )
    import capo_cloudwatchomni.types.organization_grant_permission

    out["permission"] = (
        capo_cloudwatchomni.types.organization_grant_permission._serialize_cbor(
            value["permission"]
        )
    )
    if "tags" in value:
        import capo_cloudwatchomni.types.tag_map

        out["tags"] = capo_cloudwatchomni.types.tag_map._serialize_cbor(value["tags"])
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out
