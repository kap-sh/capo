"""Generated from Smithy shape ``com.amazonaws.macie2#UserIdentity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.assumed_role
    import capo_macie2.types.aws_account
    import capo_macie2.types.aws_service
    import capo_macie2.types.federated_user
    import capo_macie2.types.iam_user
    import capo_macie2.types.user_identity_root
    import capo_macie2.types.user_identity_type


class UserIdentity(TypedDict, closed=True):
    assumed_role: NotRequired["capo_macie2.types.assumed_role.AssumedRole"]
    """<p>If the action was performed with temporary security credentials that were obtained using the AssumeRole operation of the Security Token Service (STS) API, the identifiers, session context, and other details about the identity.</p>"""
    aws_account: NotRequired["capo_macie2.types.aws_account.AwsAccount"]
    """<p>If the action was performed using the credentials for another Amazon Web Services account, the details of that account.</p>"""
    aws_service: NotRequired["capo_macie2.types.aws_service.AwsService"]
    """<p>If the action was performed by an Amazon Web Services account that belongs to an Amazon Web Services service, the name of the service.</p>"""
    federated_user: NotRequired["capo_macie2.types.federated_user.FederatedUser"]
    """<p>If the action was performed with temporary security credentials that were obtained using the GetFederationToken operation of the Security Token Service (STS) API, the identifiers, session context, and other details about the identity.</p>"""
    iam_user: NotRequired["capo_macie2.types.iam_user.IamUser"]
    """<p>If the action was performed using the credentials for an Identity and Access Management (IAM) user, the name and other details about the user.</p>"""
    root: NotRequired["capo_macie2.types.user_identity_root.UserIdentityRoot"]
    """<p>If the action was performed using the credentials for your Amazon Web Services account, the details of your account.</p>"""
    type: NotRequired["capo_macie2.types.user_identity_type.UserIdentityType"]
    """<p>The type of entity that performed the action.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UserIdentity:
    out: UserIdentity = {}  # type: ignore[typeddict-item]
    if data.get("assumedRole") is not None:
        import capo_macie2.types.assumed_role

        out["assumed_role"] = capo_macie2.types.assumed_role._deserialize_json(
            data["assumedRole"]
        )
    if data.get("awsAccount") is not None:
        import capo_macie2.types.aws_account

        out["aws_account"] = capo_macie2.types.aws_account._deserialize_json(
            data["awsAccount"]
        )
    if data.get("awsService") is not None:
        import capo_macie2.types.aws_service

        out["aws_service"] = capo_macie2.types.aws_service._deserialize_json(
            data["awsService"]
        )
    if data.get("federatedUser") is not None:
        import capo_macie2.types.federated_user

        out["federated_user"] = capo_macie2.types.federated_user._deserialize_json(
            data["federatedUser"]
        )
    if data.get("iamUser") is not None:
        import capo_macie2.types.iam_user

        out["iam_user"] = capo_macie2.types.iam_user._deserialize_json(data["iamUser"])
    if data.get("root") is not None:
        import capo_macie2.types.user_identity_root

        out["root"] = capo_macie2.types.user_identity_root._deserialize_json(
            data["root"]
        )
    if data.get("type") is not None:
        import capo_macie2.types.user_identity_type

        out["type"] = capo_macie2.types.user_identity_type._deserialize_json(
            data["type"]
        )
    return out
