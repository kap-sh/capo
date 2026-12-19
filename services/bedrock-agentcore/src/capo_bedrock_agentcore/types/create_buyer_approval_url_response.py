"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#CreateBuyerApprovalUrlResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.buyer_approval_url
    import capo_bedrock_agentcore.types.date_timestamp
    import capo_bedrock_agentcore.types.payment_intent_id
    import capo_bedrock_agentcore.types.payment_intent_version


class CreateBuyerApprovalUrlResponse(TypedDict, closed=True):
    payment_intent_id: "capo_bedrock_agentcore.types.payment_intent_id.PaymentIntentId"
    """<p>The ID of the payment intent that the buyer approval URL is for.</p>"""
    payment_intent_version: (
        "capo_bedrock_agentcore.types.payment_intent_version.PaymentIntentVersion"
    )
    """<p>The version of the payment intent that the buyer approves through this URL.</p>"""
    buyer_approval_url: (
        "capo_bedrock_agentcore.types.buyer_approval_url.BuyerApprovalUrl"
    )
    """<p>The URL that opens buyer approval for the payment intent.</p>"""
    expires_at: "capo_bedrock_agentcore.types.date_timestamp.DateTimestamp"
    """<p>The time by which the URL must first be opened.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateBuyerApprovalUrlResponse) -> dict:
    out: dict = {}
    out["paymentIntentId"] = value["payment_intent_id"]
    out["paymentIntentVersion"] = value["payment_intent_version"]
    out["buyerApprovalUrl"] = value["buyer_approval_url"]
    import capo_bedrock_agentcore.types.date_timestamp

    out["expiresAt"] = capo_bedrock_agentcore.types.date_timestamp.serialize_json(
        value["expires_at"]
    )
    return out


def deserialize_json(data: dict) -> CreateBuyerApprovalUrlResponse:
    out: CreateBuyerApprovalUrlResponse = {}  # type: ignore[typeddict-item]
    if data.get("paymentIntentId") is not None:
        out["payment_intent_id"] = data["paymentIntentId"]
    else:
        out["payment_intent_id"] = ""
    if data.get("paymentIntentVersion") is not None:
        out["payment_intent_version"] = data["paymentIntentVersion"]
    else:
        out["payment_intent_version"] = 0
    if data.get("buyerApprovalUrl") is not None:
        out["buyer_approval_url"] = data["buyerApprovalUrl"]
    else:
        out["buyer_approval_url"] = ""
    if data.get("expiresAt") is not None:
        import capo_bedrock_agentcore.types.date_timestamp

        out["expires_at"] = (
            capo_bedrock_agentcore.types.date_timestamp.deserialize_json(
                data["expiresAt"]
            )
        )
    else:
        import datetime

        out["expires_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out


def redact_sensitive(value: CreateBuyerApprovalUrlResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "buyer_approval_url" in value:
        out["buyer_approval_url"] = "*** Sensitive Data Redacted ***"
    return out
