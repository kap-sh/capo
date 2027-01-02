"""Generated from Smithy shape ``com.amazonaws.kiroadmin#ListProfilesResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.base64_encoded_pagination_token
    import capo_kiro_admin.types.profile_list


class ListProfilesResponse(TypedDict, closed=True):
    profiles: "capo_kiro_admin.types.profile_list.ProfileList"
    """The Kiro profiles in your AWS account."""
    next_token: NotRequired[
        "capo_kiro_admin.types.base64_encoded_pagination_token.Base64EncodedPaginationToken"
    ]
    """The token for the next page of results. Absent when there are no more results."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListProfilesResponse:
    out: ListProfilesResponse = {}  # type: ignore[typeddict-item]
    if data.get("profiles") is not None:
        import capo_kiro_admin.types.profile_list

        out["profiles"] = capo_kiro_admin.types.profile_list._deserialize_aws_json_1_0(
            data["profiles"]
        )
    else:
        out["profiles"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListProfilesResponse:
    out: ListProfilesResponse = {}  # type: ignore[typeddict-item]
    if data.get("profiles") is not None:
        import capo_kiro_admin.types.profile_list

        out["profiles"] = capo_kiro_admin.types.profile_list._deserialize_cbor(
            data["profiles"]
        )
    else:
        out["profiles"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListProfilesResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "profiles" in value:
        import capo_kiro_admin.types.profile_list

        out["profiles"] = capo_kiro_admin.types.profile_list._redact_sensitive(
            value["profiles"]
        )
    return out
