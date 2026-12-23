"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ListManagedLoginBrandingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.managed_login_brandings_description_list_type
    import capo_cognito_identity_provider.types.string_type


class ListManagedLoginBrandingsResponse(TypedDict, closed=True):
    managed_login_brandings: "capo_cognito_identity_provider.types.managed_login_brandings_description_list_type.ManagedLoginBrandingsDescriptionListType"
    """<p>A summary of each branding style in the requested user pool. Includes the unique identifier for later changes to a style.</p>"""
    next_token: NotRequired[
        "capo_cognito_identity_provider.types.string_type.StringType"
    ]
    """<p>The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListManagedLoginBrandingsResponse) -> dict:
    out: dict = {}
    import capo_cognito_identity_provider.types.managed_login_brandings_description_list_type

    out["ManagedLoginBrandings"] = (
        capo_cognito_identity_provider.types.managed_login_brandings_description_list_type.serialize_aws_json_1_1(
            value["managed_login_brandings"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListManagedLoginBrandingsResponse:
    out: ListManagedLoginBrandingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ManagedLoginBrandings") is not None:
        import capo_cognito_identity_provider.types.managed_login_brandings_description_list_type

        out["managed_login_brandings"] = (
            capo_cognito_identity_provider.types.managed_login_brandings_description_list_type.deserialize_aws_json_1_1(
                data["ManagedLoginBrandings"]
            )
        )
    else:
        out["managed_login_brandings"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
