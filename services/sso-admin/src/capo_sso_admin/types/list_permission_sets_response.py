"""Generated from Smithy shape ``com.amazonaws.ssoadmin#ListPermissionSetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.permission_set_list
    import capo_sso_admin.types.token


class ListPermissionSetsResponse(TypedDict, closed=True):
    permission_sets: NotRequired[
        "capo_sso_admin.types.permission_set_list.PermissionSetList"
    ]
    """<p>Defines the level of access on an Amazon Web Services account.</p>"""
    next_token: NotRequired["capo_sso_admin.types.token.Token"]
    """<p>The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListPermissionSetsResponse:
    out: ListPermissionSetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("PermissionSets") is not None:
        import capo_sso_admin.types.permission_set_list

        out["permission_sets"] = (
            capo_sso_admin.types.permission_set_list._deserialize_aws_json_1_1(
                data["PermissionSets"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
