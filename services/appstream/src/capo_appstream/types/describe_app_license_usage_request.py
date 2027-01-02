"""Generated from Smithy shape ``com.amazonaws.appstream#DescribeAppLicenseUsageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.integer
    import capo_appstream.types.string


class DescribeAppLicenseUsageRequest(TypedDict, closed=True):
    billing_period: NotRequired["capo_appstream.types.string.String"]
    """<p>Billing period for the usage record.</p> <p>Specify the value in <i>yyyy-mm</i> format. For example, for August 2025, use <i>2025-08</i>.</p>"""
    max_results: NotRequired["capo_appstream.types.integer.Integer"]
    """<p>The maximum number of results to return.</p>"""
    next_token: NotRequired["capo_appstream.types.string.String"]
    """<p>Token for pagination of results.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeAppLicenseUsageRequest) -> dict:
    out: dict = {}
    if "billing_period" in value:
        out["BillingPeriod"] = value["billing_period"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeAppLicenseUsageRequest) -> dict:
    out: dict = {}
    if "billing_period" in value:
        out["BillingPeriod"] = value["billing_period"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
