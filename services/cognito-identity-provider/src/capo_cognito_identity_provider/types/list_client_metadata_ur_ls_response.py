"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ListClientMetadataURLsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.client_metadata_url_list_type
    import capo_cognito_identity_provider.types.pagination_key_type


class ListClientMetadataURLsResponse(TypedDict, closed=True):
    next_token: NotRequired[
        "capo_cognito_identity_provider.types.pagination_key_type.PaginationKeyType"
    ]
    """<p>The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items.</p>"""
    client_metadata_ur_ls: "capo_cognito_identity_provider.types.client_metadata_url_list_type.ClientMetadataURLListType"
    """<p>The client metadata document URLs for the CIMD policy, with the cache state of each URL.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListClientMetadataURLsResponse) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    import capo_cognito_identity_provider.types.client_metadata_url_list_type

    out["ClientMetadataURLs"] = (
        capo_cognito_identity_provider.types.client_metadata_url_list_type.serialize_aws_json_1_1(
            value["client_metadata_ur_ls"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> ListClientMetadataURLsResponse:
    out: ListClientMetadataURLsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ClientMetadataURLs") is not None:
        import capo_cognito_identity_provider.types.client_metadata_url_list_type

        out["client_metadata_ur_ls"] = (
            capo_cognito_identity_provider.types.client_metadata_url_list_type.deserialize_aws_json_1_1(
                data["ClientMetadataURLs"]
            )
        )
    else:
        out["client_metadata_ur_ls"] = []
    return out
