"""Generated from Smithy shape ``com.amazonaws.kiroadmin#AssignmentSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_kiro_admin.types.principal_id
    import capo_kiro_admin.types.principal_type
    import capo_kiro_admin.types.subscription_type


class AssignmentSummary(TypedDict, closed=True):
    principal_id: "capo_kiro_admin.types.principal_id.PrincipalId"
    """The ID of the user or group."""
    principal_type: "capo_kiro_admin.types.principal_type.PrincipalType"
    """Whether `principalId` is a user or a group."""
    subscription_type: "capo_kiro_admin.types.subscription_type.SubscriptionType"
    """The subscription tier the user or group is assigned to, or `CREDIT_POOL`."""
    created_at: NotRequired["datetime.datetime"]
    """The date and time when the assignment was created. Absent for credit pool assignments and for subscriptions that have no recorded creation time."""
    expires_at: NotRequired["datetime.datetime"]
    """The date and time when the subscription ends. Present only for a cancelled subscription, which is removed after this time. Absent for active subscriptions and for credit pool assignments."""
    scheduled_subscription_type: NotRequired[
        "capo_kiro_admin.types.subscription_type.SubscriptionType"
    ]
    """The subscription tier the user or group is scheduled to change to, at `scheduledChangeAt`. Absent when no change is scheduled, when the new tier is not a Kiro subscription tier, and for credit pool assignments."""
    scheduled_change_at: NotRequired["datetime.datetime"]
    """The date and time when the scheduled tier change takes effect. Present only together with `scheduledSubscriptionType`, so absent for credit pool assignments."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AssignmentSummary:
    out: AssignmentSummary = {}  # type: ignore[typeddict-item]
    if data.get("principalId") is not None:
        out["principal_id"] = data["principalId"]
    else:
        out["principal_id"] = ""
    if data.get("principalType") is not None:
        import capo_kiro_admin.types.principal_type

        out["principal_type"] = (
            capo_kiro_admin.types.principal_type._deserialize_aws_json_1_0(
                data["principalType"]
            )
        )
    else:
        import typing

        out["principal_type"] = typing.cast(
            "capo_kiro_admin.types.principal_type.PrincipalType", ""
        )
    if data.get("subscriptionType") is not None:
        import capo_kiro_admin.types.subscription_type

        out["subscription_type"] = (
            capo_kiro_admin.types.subscription_type._deserialize_aws_json_1_0(
                data["subscriptionType"]
            )
        )
    else:
        import typing

        out["subscription_type"] = typing.cast(
            "capo_kiro_admin.types.subscription_type.SubscriptionType", ""
        )
    if data.get("createdAt") is not None:
        import capo_kiro_admin.types._prelude.timestamp

        out["created_at"] = (
            capo_kiro_admin.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["createdAt"]
            )
        )
    if data.get("expiresAt") is not None:
        import capo_kiro_admin.types._prelude.timestamp

        out["expires_at"] = (
            capo_kiro_admin.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["expiresAt"]
            )
        )
    if data.get("scheduledSubscriptionType") is not None:
        import capo_kiro_admin.types.subscription_type

        out["scheduled_subscription_type"] = (
            capo_kiro_admin.types.subscription_type._deserialize_aws_json_1_0(
                data["scheduledSubscriptionType"]
            )
        )
    if data.get("scheduledChangeAt") is not None:
        import capo_kiro_admin.types._prelude.timestamp

        out["scheduled_change_at"] = (
            capo_kiro_admin.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["scheduledChangeAt"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AssignmentSummary:
    out: AssignmentSummary = {}  # type: ignore[typeddict-item]
    if data.get("principalId") is not None:
        out["principal_id"] = data["principalId"]
    else:
        out["principal_id"] = ""
    if data.get("principalType") is not None:
        import capo_kiro_admin.types.principal_type

        out["principal_type"] = capo_kiro_admin.types.principal_type._deserialize_cbor(
            data["principalType"]
        )
    else:
        import typing

        out["principal_type"] = typing.cast(
            "capo_kiro_admin.types.principal_type.PrincipalType", ""
        )
    if data.get("subscriptionType") is not None:
        import capo_kiro_admin.types.subscription_type

        out["subscription_type"] = (
            capo_kiro_admin.types.subscription_type._deserialize_cbor(
                data["subscriptionType"]
            )
        )
    else:
        import typing

        out["subscription_type"] = typing.cast(
            "capo_kiro_admin.types.subscription_type.SubscriptionType", ""
        )
    if data.get("createdAt") is not None:
        import capo_kiro_admin.types._prelude.timestamp

        out["created_at"] = capo_kiro_admin.types._prelude.timestamp._deserialize_cbor(
            data["createdAt"]
        )
    if data.get("expiresAt") is not None:
        import capo_kiro_admin.types._prelude.timestamp

        out["expires_at"] = capo_kiro_admin.types._prelude.timestamp._deserialize_cbor(
            data["expiresAt"]
        )
    if data.get("scheduledSubscriptionType") is not None:
        import capo_kiro_admin.types.subscription_type

        out["scheduled_subscription_type"] = (
            capo_kiro_admin.types.subscription_type._deserialize_cbor(
                data["scheduledSubscriptionType"]
            )
        )
    if data.get("scheduledChangeAt") is not None:
        import capo_kiro_admin.types._prelude.timestamp

        out["scheduled_change_at"] = (
            capo_kiro_admin.types._prelude.timestamp._deserialize_cbor(
                data["scheduledChangeAt"]
            )
        )
    return out
