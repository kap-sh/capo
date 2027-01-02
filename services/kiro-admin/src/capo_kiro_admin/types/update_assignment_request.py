"""Generated from Smithy shape ``com.amazonaws.kiroadmin#UpdateAssignmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.principal_id
    import capo_kiro_admin.types.principal_type
    import capo_kiro_admin.types.subscription_type


class UpdateAssignmentRequest(TypedDict, closed=True):
    principal_id: "capo_kiro_admin.types.principal_id.PrincipalId"
    """The ID of the user or group."""
    principal_type: "capo_kiro_admin.types.principal_type.PrincipalType"
    """Whether `principalId` is a user or a group."""
    subscription_type: NotRequired[
        "capo_kiro_admin.types.subscription_type.SubscriptionType"
    ]
    """The new Kiro subscription tier."""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateAssignmentRequest) -> dict:
    out: dict = {}
    out["principalId"] = value["principal_id"]
    import capo_kiro_admin.types.principal_type

    out["principalType"] = capo_kiro_admin.types.principal_type._serialize_aws_json_1_0(
        value["principal_type"]
    )
    if "subscription_type" in value:
        import capo_kiro_admin.types.subscription_type

        out["subscriptionType"] = (
            capo_kiro_admin.types.subscription_type._serialize_aws_json_1_0(
                value["subscription_type"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateAssignmentRequest) -> dict:
    out: dict = {}
    out["principalId"] = value["principal_id"]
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
    return out
