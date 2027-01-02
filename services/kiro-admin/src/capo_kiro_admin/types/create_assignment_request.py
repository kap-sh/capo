"""Generated from Smithy shape ``com.amazonaws.kiroadmin#CreateAssignmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.assignment_type
    import capo_kiro_admin.types.principal_id
    import capo_kiro_admin.types.principal_type
    import capo_kiro_admin.types.subscription_type


class CreateAssignmentRequest(TypedDict, closed=True):
    principal_id: NotRequired["capo_kiro_admin.types.principal_id.PrincipalId"]
    """The ID of the user or group. Required unless `assignmentType` is `CREATE_POOL`."""
    principal_type: NotRequired["capo_kiro_admin.types.principal_type.PrincipalType"]
    """Whether `principalId` is a user or a group. Required unless `assignmentType` is `CREATE_POOL`."""
    subscription_type: NotRequired[
        "capo_kiro_admin.types.subscription_type.SubscriptionType"
    ]
    """The Kiro subscription tier to assign, or `CREDIT_POOL` to add the user or group to the credit pool."""
    assignment_type: NotRequired["capo_kiro_admin.types.assignment_type.AssignmentType"]
    """The type of request. The default is `ASSIGN_PRINCIPAL`. - `ASSIGN_PRINCIPAL` - Subscribes a user or group, or adds them to the credit pool. - `CREATE_POOL` - Creates the credit pool. Use with `subscriptionType` set to `CREDIT_POOL`, and don't specify a user or group."""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CreateAssignmentRequest) -> dict:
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
    if "subscription_type" in value:
        import capo_kiro_admin.types.subscription_type

        out["subscriptionType"] = (
            capo_kiro_admin.types.subscription_type._serialize_aws_json_1_0(
                value["subscription_type"]
            )
        )
    if "assignment_type" in value:
        import capo_kiro_admin.types.assignment_type

        out["assignmentType"] = (
            capo_kiro_admin.types.assignment_type._serialize_aws_json_1_0(
                value["assignment_type"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateAssignmentRequest) -> dict:
    out: dict = {}
    if "principal_id" in value:
        out["principalId"] = value["principal_id"]
    if "principal_type" in value:
        import capo_kiro_admin.types.principal_type

        out["principalType"] = capo_kiro_admin.types.principal_type._serialize_cbor(
            value["principal_type"]
        )
    if "subscription_type" in value:
        import capo_kiro_admin.types.subscription_type

        out["subscriptionType"] = (
            capo_kiro_admin.types.subscription_type._serialize_cbor(
                value["subscription_type"]
            )
        )
    if "assignment_type" in value:
        import capo_kiro_admin.types.assignment_type

        out["assignmentType"] = capo_kiro_admin.types.assignment_type._serialize_cbor(
            value["assignment_type"]
        )
    return out
