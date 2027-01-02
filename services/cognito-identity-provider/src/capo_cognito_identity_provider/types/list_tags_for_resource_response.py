"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.user_pool_tags_type


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired[
        "capo_cognito_identity_provider.types.user_pool_tags_type.UserPoolTagsType"
    ]
    """<p>The tags that are assigned to the user pool.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_cognito_identity_provider.types.user_pool_tags_type

        out["tags"] = (
            capo_cognito_identity_provider.types.user_pool_tags_type._deserialize_aws_json_1_1(
                data["Tags"]
            )
        )
    return out
