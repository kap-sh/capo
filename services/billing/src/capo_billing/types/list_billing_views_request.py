"""Generated from Smithy shape ``com.amazonaws.billing#ListBillingViewsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billing.types.account_id
    import capo_billing.types.active_time_range
    import capo_billing.types.billing_view_arn_list
    import capo_billing.types.billing_view_type_list
    import capo_billing.types.billing_views_max_results
    import capo_billing.types.page_token
    import capo_billing.types.string_searches


class ListBillingViewsRequest(TypedDict, closed=True):
    active_time_range: NotRequired[
        "capo_billing.types.active_time_range.ActiveTimeRange"
    ]
    """<p> The time range for the billing views listed. <code>PRIMARY</code> billing view is always listed. <code>BILLING_GROUP</code> billing views are listed for time ranges when the associated billing group resource in Billing Conductor is active. The time range must be within one calendar month. </p>"""
    arns: NotRequired["capo_billing.types.billing_view_arn_list.BillingViewArnList"]
    """<p>The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view. </p>"""
    billing_view_types: NotRequired[
        "capo_billing.types.billing_view_type_list.BillingViewTypeList"
    ]
    """<p>The type of billing view.</p>"""
    names: NotRequired["capo_billing.types.string_searches.StringSearches"]
    """<p> Filters the list of billing views by name. You can specify search criteria to match billing view names based on the search option provided. </p>"""
    owner_account_id: NotRequired["capo_billing.types.account_id.AccountId"]
    """<p> The list of owners of the billing view. </p>"""
    source_account_id: NotRequired["capo_billing.types.account_id.AccountId"]
    """<p> Filters the results to include only billing views that use the specified account as a source. </p>"""
    max_results: NotRequired[
        "capo_billing.types.billing_views_max_results.BillingViewsMaxResults"
    ]
    """<p>The maximum number of billing views to retrieve. Default is 100. </p>"""
    next_token: NotRequired["capo_billing.types.page_token.PageToken"]
    """<p>The pagination token that is used on subsequent calls to list billing views.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListBillingViewsRequest) -> dict:
    out: dict = {}
    if "active_time_range" in value:
        import capo_billing.types.active_time_range

        out["activeTimeRange"] = (
            capo_billing.types.active_time_range._serialize_aws_json_1_0(
                value["active_time_range"]
            )
        )
    if "arns" in value:
        import capo_billing.types.billing_view_arn_list

        out["arns"] = capo_billing.types.billing_view_arn_list._serialize_aws_json_1_0(
            value["arns"]
        )
    if "billing_view_types" in value:
        import capo_billing.types.billing_view_type_list

        out["billingViewTypes"] = (
            capo_billing.types.billing_view_type_list._serialize_aws_json_1_0(
                value["billing_view_types"]
            )
        )
    if "names" in value:
        import capo_billing.types.string_searches

        out["names"] = capo_billing.types.string_searches._serialize_aws_json_1_0(
            value["names"]
        )
    if "owner_account_id" in value:
        out["ownerAccountId"] = value["owner_account_id"]
    if "source_account_id" in value:
        out["sourceAccountId"] = value["source_account_id"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
