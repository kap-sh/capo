"""Generated from Smithy shape ``com.amazonaws.kiroadmin#SetUsageLimitRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.idempotency_token
    import capo_kiro_admin.types.resource_type
    import capo_kiro_admin.types.usage_limit_scope


class SetUsageLimitRequest(TypedDict, closed=True):
    scope: "capo_kiro_admin.types.usage_limit_scope.UsageLimitScope"
    """What the limit applies to."""
    scope_id: "str"
    """The ID of what the limit applies to: your AWS account ID for `POOL`, the group ID for `GROUP`, or the user ID for `USER`."""
    resource_type: "capo_kiro_admin.types.resource_type.ResourceType"
    """The resource to limit. Use `CREDIT`."""
    usage_limit: NotRequired["float"]
    """The limit, in credits. If you don't specify a limit, Kiro removes the existing limit for this scope."""
    client_token: NotRequired[
        "capo_kiro_admin.types.idempotency_token.IdempotencyToken"
    ]
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you don't specify one, the AWS SDK generates one."""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SetUsageLimitRequest) -> dict:
    out: dict = {}
    import capo_kiro_admin.types.usage_limit_scope

    out["scope"] = capo_kiro_admin.types.usage_limit_scope._serialize_aws_json_1_0(
        value["scope"]
    )
    out["scopeId"] = value["scope_id"]
    import capo_kiro_admin.types.resource_type

    out["resourceType"] = capo_kiro_admin.types.resource_type._serialize_aws_json_1_0(
        value["resource_type"]
    )
    if "usage_limit" in value:
        out["usageLimit"] = (
            "NaN"
            if value["usage_limit"] != value["usage_limit"]
            else "Infinity"
            if value["usage_limit"] == float("inf")
            else "-Infinity"
            if value["usage_limit"] == float("-inf")
            else value["usage_limit"]
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SetUsageLimitRequest) -> dict:
    out: dict = {}
    import capo_kiro_admin.types.usage_limit_scope

    out["scope"] = capo_kiro_admin.types.usage_limit_scope._serialize_cbor(
        value["scope"]
    )
    out["scopeId"] = value["scope_id"]
    import capo_kiro_admin.types.resource_type

    out["resourceType"] = capo_kiro_admin.types.resource_type._serialize_cbor(
        value["resource_type"]
    )
    if "usage_limit" in value:
        out["usageLimit"] = value["usage_limit"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out
