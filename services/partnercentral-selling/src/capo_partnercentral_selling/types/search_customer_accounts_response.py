"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#SearchCustomerAccountsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.customer_account_summary_list
    import capo_partnercentral_selling.types.next_token


class SearchCustomerAccountsResponse(TypedDict, closed=True):
    customer_account_summaries: "capo_partnercentral_selling.types.customer_account_summary_list.CustomerAccountSummaryList"
    """<p>The customer accounts that match the request.</p>"""
    next_token: NotRequired["capo_partnercentral_selling.types.next_token.NextToken"]
    """<p>The token to retrieve the next page of results. This value is absent when there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: SearchCustomerAccountsResponse) -> dict:
    out: dict = {}
    import capo_partnercentral_selling.types.customer_account_summary_list

    out["CustomerAccountSummaries"] = (
        capo_partnercentral_selling.types.customer_account_summary_list.serialize_aws_json_1_0(
            value["customer_account_summaries"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_0(data: dict) -> SearchCustomerAccountsResponse:
    out: SearchCustomerAccountsResponse = {}  # type: ignore[typeddict-item]
    if data.get("CustomerAccountSummaries") is not None:
        import capo_partnercentral_selling.types.customer_account_summary_list

        out["customer_account_summaries"] = (
            capo_partnercentral_selling.types.customer_account_summary_list.deserialize_aws_json_1_0(
                data["CustomerAccountSummaries"]
            )
        )
    else:
        out["customer_account_summaries"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def redact_sensitive(value: SearchCustomerAccountsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "customer_account_summaries" in value:
        import capo_partnercentral_selling.types.customer_account_summary_list

        out["customer_account_summaries"] = (
            capo_partnercentral_selling.types.customer_account_summary_list.redact_sensitive(
                value["customer_account_summaries"]
            )
        )
    return out
