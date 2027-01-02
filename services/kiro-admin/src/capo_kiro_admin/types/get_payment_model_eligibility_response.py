"""Generated from Smithy shape ``com.amazonaws.kiroadmin#GetPaymentModelEligibilityResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.payment_model


class GetPaymentModelEligibilityResponse(TypedDict, closed=True):
    payment_model: "capo_kiro_admin.types.payment_model.PaymentModel"
    """How your account pays, or would pay, for its credit pool."""
    is_member_account: NotRequired["bool"]
    """Indicates whether another account pays for this account. `true` for a member account in consolidated billing, or an account whose billing was transferred to another account. `false` for an account that pays for itself. Always returned on a successful response."""
    is_sor_supported: NotRequired["bool"]
    """Indicates whether credit pooling is available for your account's seller of record, the AWS entity that bills you."""
    is_individual_subscription_allowed: NotRequired["bool"]
    """Indicates whether your account can add individual Kiro subscriptions, outside the credit pool, with CreateAssignment. CreateAssignment applies the same rule. When `false`, give users access through the credit pool. If the field is absent, treat individual subscriptions as not allowed."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetPaymentModelEligibilityResponse:
    out: GetPaymentModelEligibilityResponse = {}  # type: ignore[typeddict-item]
    if data.get("paymentModel") is not None:
        import capo_kiro_admin.types.payment_model

        out["payment_model"] = (
            capo_kiro_admin.types.payment_model._deserialize_aws_json_1_0(
                data["paymentModel"]
            )
        )
    else:
        import typing

        out["payment_model"] = typing.cast(
            "capo_kiro_admin.types.payment_model.PaymentModel", ""
        )
    if data.get("isMemberAccount") is not None:
        out["is_member_account"] = data["isMemberAccount"]
    if data.get("isSorSupported") is not None:
        out["is_sor_supported"] = data["isSorSupported"]
    if data.get("isIndividualSubscriptionAllowed") is not None:
        out["is_individual_subscription_allowed"] = data[
            "isIndividualSubscriptionAllowed"
        ]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetPaymentModelEligibilityResponse:
    out: GetPaymentModelEligibilityResponse = {}  # type: ignore[typeddict-item]
    if data.get("paymentModel") is not None:
        import capo_kiro_admin.types.payment_model

        out["payment_model"] = capo_kiro_admin.types.payment_model._deserialize_cbor(
            data["paymentModel"]
        )
    else:
        import typing

        out["payment_model"] = typing.cast(
            "capo_kiro_admin.types.payment_model.PaymentModel", ""
        )
    if data.get("isMemberAccount") is not None:
        out["is_member_account"] = data["isMemberAccount"]
    if data.get("isSorSupported") is not None:
        out["is_sor_supported"] = data["isSorSupported"]
    if data.get("isIndividualSubscriptionAllowed") is not None:
        out["is_individual_subscription_allowed"] = data[
            "isIndividualSubscriptionAllowed"
        ]
    return out
