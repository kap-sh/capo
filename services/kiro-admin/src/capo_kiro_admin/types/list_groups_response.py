"""Generated from Smithy shape ``com.amazonaws.kiroadmin#ListGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.base64_encoded_pagination_token
    import capo_kiro_admin.types.groups


class ListGroupsResponse(TypedDict, closed=True):
    groups: "capo_kiro_admin.types.groups.Groups"
    """The groups in the external identity provider that is connected to the specified Kiro profile, or in the specified credit pool."""
    next_token: NotRequired[
        "capo_kiro_admin.types.base64_encoded_pagination_token.Base64EncodedPaginationToken"
    ]
    """The token to use in a later request to get the next page of results. Absent when there are no more results."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListGroupsResponse:
    out: ListGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("groups") is not None:
        import capo_kiro_admin.types.groups

        out["groups"] = capo_kiro_admin.types.groups._deserialize_aws_json_1_0(
            data["groups"]
        )
    else:
        out["groups"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListGroupsResponse:
    out: ListGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("groups") is not None:
        import capo_kiro_admin.types.groups

        out["groups"] = capo_kiro_admin.types.groups._deserialize_cbor(data["groups"])
    else:
        out["groups"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
