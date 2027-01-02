"""Generated from Smithy shape ``com.amazonaws.kiroadmin#DeleteAssignmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.deletion_mode
    import capo_kiro_admin.types.deletion_scope
    import capo_kiro_admin.types.principal_id
    import capo_kiro_admin.types.principal_type
    import capo_kiro_admin.types.subscription_type


class DeleteAssignmentRequest(TypedDict, closed=True):
    principal_id: NotRequired["capo_kiro_admin.types.principal_id.PrincipalId"]
    """The ID of the user or group. Required unless `deletionScope` is `RECONCILE_STALE`."""
    principal_type: NotRequired["capo_kiro_admin.types.principal_type.PrincipalType"]
    """Whether `principalId` is a user or a group. Required unless `deletionScope` is `RECONCILE_STALE`."""
    deletion_mode: NotRequired["capo_kiro_admin.types.deletion_mode.DeletionMode"]
    """When access ends. - `IMMEDIATE` - Access ends now. Billing continues to the end of the billing period. - `END_OF_PERIOD` - Access and billing both end at the end of the billing period."""
    subscription_type: NotRequired[
        "capo_kiro_admin.types.subscription_type.SubscriptionType"
    ]
    """The subscription type of the assignment to delete. Use `CREDIT_POOL` to remove the user or group from the credit pool."""
    deletion_scope: NotRequired["capo_kiro_admin.types.deletion_scope.DeletionScope"]
    """The scope of the request. The default is `PRINCIPAL`. - `PRINCIPAL` - Deletes the assignment for `principalId`. - `RECONCILE_STALE` - Removes the IAM Identity Center application assignments of users and groups in the profile that no longer have a Kiro subscription. Don't specify `principalId` or `principalType`."""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteAssignmentRequest) -> dict:
    out: dict = {}
    if "principal_id" in value:
        out["principalId"] = value["principal_id"]
    if "principal_type" in value:
        import capo_kiro_admin.types.principal_type

        out["principalType"] = (
            capo_kiro_admin.types.principal_type._serialize_aws_json_1_0(
                value["principal_type"]
            )
        )
    if "deletion_mode" in value:
        import capo_kiro_admin.types.deletion_mode

        out["deletionMode"] = (
            capo_kiro_admin.types.deletion_mode._serialize_aws_json_1_0(
                value["deletion_mode"]
            )
        )
    if "subscription_type" in value:
        import capo_kiro_admin.types.subscription_type

        out["subscriptionType"] = (
            capo_kiro_admin.types.subscription_type._serialize_aws_json_1_0(
                value["subscription_type"]
            )
        )
    if "deletion_scope" in value:
        import capo_kiro_admin.types.deletion_scope

        out["deletionScope"] = (
            capo_kiro_admin.types.deletion_scope._serialize_aws_json_1_0(
                value["deletion_scope"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteAssignmentRequest) -> dict:
    out: dict = {}
    if "principal_id" in value:
        out["principalId"] = value["principal_id"]
    if "principal_type" in value:
        import capo_kiro_admin.types.principal_type

        out["principalType"] = capo_kiro_admin.types.principal_type._serialize_cbor(
            value["principal_type"]
        )
    if "deletion_mode" in value:
        import capo_kiro_admin.types.deletion_mode

        out["deletionMode"] = capo_kiro_admin.types.deletion_mode._serialize_cbor(
            value["deletion_mode"]
        )
    if "subscription_type" in value:
        import capo_kiro_admin.types.subscription_type

        out["subscriptionType"] = (
            capo_kiro_admin.types.subscription_type._serialize_cbor(
                value["subscription_type"]
            )
        )
    if "deletion_scope" in value:
        import capo_kiro_admin.types.deletion_scope

        out["deletionScope"] = capo_kiro_admin.types.deletion_scope._serialize_cbor(
            value["deletion_scope"]
        )
    return out
