"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ListAccessGrantsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.access_grant_permission
    import capo_cloudwatchomni.types.access_grant_principal_type
    import capo_cloudwatchomni.types.domain_id
    import capo_cloudwatchomni.types.next_token
    import capo_cloudwatchomni.types.principal_id
    import capo_cloudwatchomni.types.space_id


class ListAccessGrantsInput(TypedDict, closed=True):
    domain_id: NotRequired["capo_cloudwatchomni.types.domain_id.DomainId"]
    """Filter by domain ID."""
    space_id: NotRequired["capo_cloudwatchomni.types.space_id.SpaceId"]
    """Filter by space ID."""
    principal_id: NotRequired["capo_cloudwatchomni.types.principal_id.PrincipalId"]
    """Filter by principal ID."""
    principal_type: NotRequired[
        "capo_cloudwatchomni.types.access_grant_principal_type.AccessGrantPrincipalType"
    ]
    """Filter by principal type."""
    permission: NotRequired[
        "capo_cloudwatchomni.types.access_grant_permission.AccessGrantPermission"
    ]
    """Filter by permission level."""
    next_token: NotRequired["capo_cloudwatchomni.types.next_token.NextToken"]
    """A token to retrieve the next page of results. Supply the same filters used on the request that returned it. Tokens expire after 24 hours."""
    max_results: NotRequired["int"]
    """The maximum number of access grants to return per page. Defaults to 100. A page can contain fewer results than this value even when more results remain; continue while nextToken is present."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListAccessGrantsInput) -> dict:
    out: dict = {}
    if "domain_id" in value:
        out["domainId"] = value["domain_id"]
    if "space_id" in value:
        out["spaceId"] = value["space_id"]
    if "principal_id" in value:
        out["principalId"] = value["principal_id"]
    if "principal_type" in value:
        import capo_cloudwatchomni.types.access_grant_principal_type

        out["principalType"] = (
            capo_cloudwatchomni.types.access_grant_principal_type._serialize_cbor(
                value["principal_type"]
            )
        )
    if "permission" in value:
        import capo_cloudwatchomni.types.access_grant_permission

        out["permission"] = (
            capo_cloudwatchomni.types.access_grant_permission._serialize_cbor(
                value["permission"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
