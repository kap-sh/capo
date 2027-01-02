"""Generated from Smithy shape ``com.amazonaws.kiroadmin#ListUsageLimitsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.base64_encoded_pagination_token
    import capo_kiro_admin.types.resource_type
    import capo_kiro_admin.types.usage_limit_scope


class ListUsageLimitsRequest(TypedDict, closed=True):
    scope: NotRequired["capo_kiro_admin.types.usage_limit_scope.UsageLimitScope"]
    """Return only limits set at this scope. If you don't specify a scope, the response includes limits at every scope."""
    scope_id: NotRequired["str"]
    """Return only the limit for this ID: your AWS account ID for `POOL`, the group ID for `GROUP`, or the user ID for `USER`. Use with `scope`."""
    resource_type: NotRequired["capo_kiro_admin.types.resource_type.ResourceType"]
    """Return only limits on this resource. If you don't specify a resource type, the response includes limits on every resource."""
    max_results: NotRequired["int"]
    """The maximum number of results to return in one response. The response can contain fewer results even when more are available; use `nextToken` to get them."""
    next_token: NotRequired[
        "capo_kiro_admin.types.base64_encoded_pagination_token.Base64EncodedPaginationToken"
    ]
    """The token for the next page of results, from the `nextToken` of a previous response. Use the same filter values as the request that returned the token."""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListUsageLimitsRequest) -> dict:
    out: dict = {}
    if "scope" in value:
        import capo_kiro_admin.types.usage_limit_scope

        out["scope"] = capo_kiro_admin.types.usage_limit_scope._serialize_aws_json_1_0(
            value["scope"]
        )
    if "scope_id" in value:
        out["scopeId"] = value["scope_id"]
    if "resource_type" in value:
        import capo_kiro_admin.types.resource_type

        out["resourceType"] = (
            capo_kiro_admin.types.resource_type._serialize_aws_json_1_0(
                value["resource_type"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListUsageLimitsRequest) -> dict:
    out: dict = {}
    if "scope" in value:
        import capo_kiro_admin.types.usage_limit_scope

        out["scope"] = capo_kiro_admin.types.usage_limit_scope._serialize_cbor(
            value["scope"]
        )
    if "scope_id" in value:
        out["scopeId"] = value["scope_id"]
    if "resource_type" in value:
        import capo_kiro_admin.types.resource_type

        out["resourceType"] = capo_kiro_admin.types.resource_type._serialize_cbor(
            value["resource_type"]
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
