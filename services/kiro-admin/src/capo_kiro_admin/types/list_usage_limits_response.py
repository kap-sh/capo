"""Generated from Smithy shape ``com.amazonaws.kiroadmin#ListUsageLimitsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.base64_encoded_pagination_token
    import capo_kiro_admin.types.usage_limit_list


class ListUsageLimitsResponse(TypedDict, closed=True):
    usage_limits: "capo_kiro_admin.types.usage_limit_list.UsageLimitList"
    """The credit usage limits that match the request filters."""
    next_token: NotRequired[
        "capo_kiro_admin.types.base64_encoded_pagination_token.Base64EncodedPaginationToken"
    ]
    """The token to use in a later request to get the next page of results. Absent when there are no more results."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListUsageLimitsResponse:
    out: ListUsageLimitsResponse = {}  # type: ignore[typeddict-item]
    if data.get("usageLimits") is not None:
        import capo_kiro_admin.types.usage_limit_list

        out["usage_limits"] = (
            capo_kiro_admin.types.usage_limit_list._deserialize_aws_json_1_0(
                data["usageLimits"]
            )
        )
    else:
        out["usage_limits"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListUsageLimitsResponse:
    out: ListUsageLimitsResponse = {}  # type: ignore[typeddict-item]
    if data.get("usageLimits") is not None:
        import capo_kiro_admin.types.usage_limit_list

        out["usage_limits"] = capo_kiro_admin.types.usage_limit_list._deserialize_cbor(
            data["usageLimits"]
        )
    else:
        out["usage_limits"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
