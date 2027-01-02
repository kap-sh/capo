"""Generated from Smithy shape ``com.amazonaws.kiroadmin#ListCreditPurchasesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.base64_encoded_pagination_token
    import capo_kiro_admin.types.credit_purchase_list


class ListCreditPurchasesResponse(TypedDict, closed=True):
    credit_purchases: "capo_kiro_admin.types.credit_purchase_list.CreditPurchaseList"
    """The credit purchases for the credit pool that match `status`, if you specified one."""
    next_token: NotRequired[
        "capo_kiro_admin.types.base64_encoded_pagination_token.Base64EncodedPaginationToken"
    ]
    """The token to use in a later request to get the next page of results. Absent when there are no more results."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListCreditPurchasesResponse:
    out: ListCreditPurchasesResponse = {}  # type: ignore[typeddict-item]
    if data.get("creditPurchases") is not None:
        import capo_kiro_admin.types.credit_purchase_list

        out["credit_purchases"] = (
            capo_kiro_admin.types.credit_purchase_list._deserialize_aws_json_1_0(
                data["creditPurchases"]
            )
        )
    else:
        out["credit_purchases"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListCreditPurchasesResponse:
    out: ListCreditPurchasesResponse = {}  # type: ignore[typeddict-item]
    if data.get("creditPurchases") is not None:
        import capo_kiro_admin.types.credit_purchase_list

        out["credit_purchases"] = (
            capo_kiro_admin.types.credit_purchase_list._deserialize_cbor(
                data["creditPurchases"]
            )
        )
    else:
        out["credit_purchases"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
