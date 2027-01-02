"""Generated from Smithy shape ``com.amazonaws.sagemaker#UserContext``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.iam_identity
    import capo_sagemaker.types.string


class UserContext(TypedDict, closed=True):
    user_profile_arn: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the user's profile.</p>"""
    user_profile_name: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The name of the user's profile.</p>"""
    domain_id: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The domain associated with the user.</p>"""
    iam_identity: NotRequired["capo_sagemaker.types.iam_identity.IamIdentity"]
    """<p>The IAM Identity details associated with the user. These details are associated with model package groups, model packages, project entities, hubs, and hub content only.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UserContext:
    out: UserContext = {}  # type: ignore[typeddict-item]
    if data.get("UserProfileArn") is not None:
        out["user_profile_arn"] = data["UserProfileArn"]
    if data.get("UserProfileName") is not None:
        out["user_profile_name"] = data["UserProfileName"]
    if data.get("DomainId") is not None:
        out["domain_id"] = data["DomainId"]
    if data.get("IamIdentity") is not None:
        import capo_sagemaker.types.iam_identity

        out["iam_identity"] = (
            capo_sagemaker.types.iam_identity._deserialize_aws_json_1_1(
                data["IamIdentity"]
            )
        )
    return out
