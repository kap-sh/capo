"""Generated from Smithy shape ``com.amazonaws.kiroadmin#ListGroupsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.base64_encoded_pagination_token
    import capo_kiro_admin.types.profile_or_credit_pool_arn


class ListGroupsRequest(TypedDict, closed=True):
    profile_arn: (
        "capo_kiro_admin.types.profile_or_credit_pool_arn.ProfileOrCreditPoolArn"
    )
    """The Amazon Resource Name (ARN) of your Kiro profile, or of its credit pool."""
    max_results: NotRequired["int"]
    """The maximum number of results to return in one response. The response can contain fewer results even when more are available; use `nextToken` to get them."""
    next_token: NotRequired[
        "capo_kiro_admin.types.base64_encoded_pagination_token.Base64EncodedPaginationToken"
    ]
    """The token for the next page of results, from the `nextToken` of a previous response."""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListGroupsRequest) -> dict:
    out: dict = {}
    out["profileArn"] = value["profile_arn"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListGroupsRequest) -> dict:
    out: dict = {}
    out["profileArn"] = value["profile_arn"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
