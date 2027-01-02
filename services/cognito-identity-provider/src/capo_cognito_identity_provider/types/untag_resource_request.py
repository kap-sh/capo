"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.arn_type
    import capo_cognito_identity_provider.types.user_pool_tags_list_type


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_cognito_identity_provider.types.arn_type.ArnType"
    """<p>The Amazon Resource Name (ARN) of the user pool that the tags are assigned to.</p>"""
    tag_keys: "capo_cognito_identity_provider.types.user_pool_tags_list_type.UserPoolTagsListType"
    """<p>An array of tag keys that you want to remove from the user pool.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_cognito_identity_provider.types.user_pool_tags_list_type

    out["TagKeys"] = (
        capo_cognito_identity_provider.types.user_pool_tags_list_type._serialize_aws_json_1_1(
            value["tag_keys"]
        )
    )
    return out
