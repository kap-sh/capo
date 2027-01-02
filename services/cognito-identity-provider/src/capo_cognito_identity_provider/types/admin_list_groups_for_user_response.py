"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#AdminListGroupsForUserResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.group_list_type
    import capo_cognito_identity_provider.types.pagination_key


class AdminListGroupsForUserResponse(TypedDict, closed=True):
    groups: NotRequired[
        "capo_cognito_identity_provider.types.group_list_type.GroupListType"
    ]
    """<p>An array of groups and information about them.</p>"""
    next_token: NotRequired[
        "capo_cognito_identity_provider.types.pagination_key.PaginationKey"
    ]
    """<p>The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AdminListGroupsForUserResponse:
    out: AdminListGroupsForUserResponse = {}  # type: ignore[typeddict-item]
    if data.get("Groups") is not None:
        import capo_cognito_identity_provider.types.group_list_type

        out["groups"] = (
            capo_cognito_identity_provider.types.group_list_type._deserialize_aws_json_1_1(
                data["Groups"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
