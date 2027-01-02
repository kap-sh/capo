"""Generated from Smithy shape ``com.amazonaws.kiroadmin#UsageLimitSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_kiro_admin.types.resource_type
    import capo_kiro_admin.types.usage_limit_scope


class UsageLimitSummary(TypedDict, closed=True):
    scope: "capo_kiro_admin.types.usage_limit_scope.UsageLimitScope"
    """What the limit applies to."""
    scope_id: "str"
    """The ID of what the limit applies to: your AWS account ID for `POOL`, the group ID for `GROUP`, or the user ID for `USER`."""
    resource_type: "capo_kiro_admin.types.resource_type.ResourceType"
    """The resource that is limited."""
    usage_limit: NotRequired["float"]
    """The limit, in credits. Absent when the scope has no limit."""
    effective_from: "datetime.datetime"
    """The date and time when the limit took effect."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UsageLimitSummary:
    out: UsageLimitSummary = {}  # type: ignore[typeddict-item]
    if data.get("scope") is not None:
        import capo_kiro_admin.types.usage_limit_scope

        out["scope"] = (
            capo_kiro_admin.types.usage_limit_scope._deserialize_aws_json_1_0(
                data["scope"]
            )
        )
    else:
        import typing

        out["scope"] = typing.cast(
            "capo_kiro_admin.types.usage_limit_scope.UsageLimitScope", ""
        )
    if data.get("scopeId") is not None:
        out["scope_id"] = data["scopeId"]
    else:
        out["scope_id"] = ""
    if data.get("resourceType") is not None:
        import capo_kiro_admin.types.resource_type

        out["resource_type"] = (
            capo_kiro_admin.types.resource_type._deserialize_aws_json_1_0(
                data["resourceType"]
            )
        )
    else:
        import typing

        out["resource_type"] = typing.cast(
            "capo_kiro_admin.types.resource_type.ResourceType", ""
        )
    if data.get("usageLimit") is not None:
        out["usage_limit"] = float(data["usageLimit"])
    if data.get("effectiveFrom") is not None:
        import capo_kiro_admin.types._prelude.timestamp

        out["effective_from"] = (
            capo_kiro_admin.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["effectiveFrom"]
            )
        )
    else:
        import datetime

        out["effective_from"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UsageLimitSummary:
    out: UsageLimitSummary = {}  # type: ignore[typeddict-item]
    if data.get("scope") is not None:
        import capo_kiro_admin.types.usage_limit_scope

        out["scope"] = capo_kiro_admin.types.usage_limit_scope._deserialize_cbor(
            data["scope"]
        )
    else:
        import typing

        out["scope"] = typing.cast(
            "capo_kiro_admin.types.usage_limit_scope.UsageLimitScope", ""
        )
    if data.get("scopeId") is not None:
        out["scope_id"] = data["scopeId"]
    else:
        out["scope_id"] = ""
    if data.get("resourceType") is not None:
        import capo_kiro_admin.types.resource_type

        out["resource_type"] = capo_kiro_admin.types.resource_type._deserialize_cbor(
            data["resourceType"]
        )
    else:
        import typing

        out["resource_type"] = typing.cast(
            "capo_kiro_admin.types.resource_type.ResourceType", ""
        )
    if data.get("usageLimit") is not None:
        out["usage_limit"] = float(data["usageLimit"])
    if data.get("effectiveFrom") is not None:
        import capo_kiro_admin.types._prelude.timestamp

        out["effective_from"] = (
            capo_kiro_admin.types._prelude.timestamp._deserialize_cbor(
                data["effectiveFrom"]
            )
        )
    else:
        import datetime

        out["effective_from"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
