"""Generated from Smithy shape ``com.amazonaws.kiroadmin#ListCreditPurchasesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.base64_encoded_pagination_token
    import capo_kiro_admin.types.credit_purchase_status


class ListCreditPurchasesRequest(TypedDict, closed=True):
    status: NotRequired[
        "capo_kiro_admin.types.credit_purchase_status.CreditPurchaseStatus"
    ]
    """Return only purchases with this status."""
    max_results: NotRequired["int"]
    """The maximum number of results to return in one response. The response can contain fewer results even when more are available; use `nextToken` to get them."""
    next_token: NotRequired[
        "capo_kiro_admin.types.base64_encoded_pagination_token.Base64EncodedPaginationToken"
    ]
    """The token for the next page of results, from the `nextToken` of a previous response. Use the same filter values as the request that returned the token."""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListCreditPurchasesRequest) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_kiro_admin.types.credit_purchase_status

        out["status"] = (
            capo_kiro_admin.types.credit_purchase_status._serialize_aws_json_1_0(
                value["status"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListCreditPurchasesRequest) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_kiro_admin.types.credit_purchase_status

        out["status"] = capo_kiro_admin.types.credit_purchase_status._serialize_cbor(
            value["status"]
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
