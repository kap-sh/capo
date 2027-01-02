"""Generated from Smithy shape ``com.amazonaws.kiroadmin#CreditPurchase``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_kiro_admin.types.credit_purchase_source
    import capo_kiro_admin.types.credit_purchase_status
    import capo_kiro_admin.types.credit_quantity
    import capo_kiro_admin.types.entitlement_id


class CreditPurchase(TypedDict, closed=True):
    entitlement_id: "capo_kiro_admin.types.entitlement_id.EntitlementId"
    """The ID of the credit purchase."""
    quantity: "capo_kiro_admin.types.credit_quantity.CreditQuantity"
    """The number of credits bought."""
    status: "capo_kiro_admin.types.credit_purchase_status.CreditPurchaseStatus"
    """The status of the purchase."""
    source: NotRequired[
        "capo_kiro_admin.types.credit_purchase_source.CreditPurchaseSource"
    ]
    """How the purchase was made."""
    created_at: NotRequired["datetime.datetime"]
    """The date and time when the credits were bought."""
    expires_at: NotRequired["datetime.datetime"]
    """The date and time when unused credits from this purchase expire."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreditPurchase:
    out: CreditPurchase = {}  # type: ignore[typeddict-item]
    if data.get("entitlementId") is not None:
        out["entitlement_id"] = data["entitlementId"]
    else:
        out["entitlement_id"] = ""
    if data.get("quantity") is not None:
        out["quantity"] = data["quantity"]
    else:
        out["quantity"] = 0
    if data.get("status") is not None:
        import capo_kiro_admin.types.credit_purchase_status

        out["status"] = (
            capo_kiro_admin.types.credit_purchase_status._deserialize_aws_json_1_0(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_kiro_admin.types.credit_purchase_status.CreditPurchaseStatus", ""
        )
    if data.get("source") is not None:
        import capo_kiro_admin.types.credit_purchase_source

        out["source"] = (
            capo_kiro_admin.types.credit_purchase_source._deserialize_aws_json_1_0(
                data["source"]
            )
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
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreditPurchase:
    out: CreditPurchase = {}  # type: ignore[typeddict-item]
    if data.get("entitlementId") is not None:
        out["entitlement_id"] = data["entitlementId"]
    else:
        out["entitlement_id"] = ""
    if data.get("quantity") is not None:
        out["quantity"] = data["quantity"]
    else:
        out["quantity"] = 0
    if data.get("status") is not None:
        import capo_kiro_admin.types.credit_purchase_status

        out["status"] = capo_kiro_admin.types.credit_purchase_status._deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_kiro_admin.types.credit_purchase_status.CreditPurchaseStatus", ""
        )
    if data.get("source") is not None:
        import capo_kiro_admin.types.credit_purchase_source

        out["source"] = capo_kiro_admin.types.credit_purchase_source._deserialize_cbor(
            data["source"]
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
    return out
