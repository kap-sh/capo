"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetAppRevenueSummaryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.billing_period
    import capo_appmonetization.types.request_scope
    import capo_appmonetization.types.revenue_summary_dimension
    import capo_appmonetization.types.revenue_summary_filter_by


class GetAppRevenueSummaryRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    period: NotRequired["capo_appmonetization.types.billing_period.BillingPeriod"]
    """The billing period, in "YYYY-MM" form. Defaults to the current month when omitted."""
    group_by: NotRequired[
        "capo_appmonetization.types.revenue_summary_dimension.RevenueSummaryDimension"
    ]
    """The breakdown dimension. Defaults to PLAN when omitted."""
    filter_by: NotRequired[
        "capo_appmonetization.types.revenue_summary_filter_by.RevenueSummaryFilterBy"
    ]
    """Filter constraints keyed by dimension. A filter dimension may differ from groupBy."""
    scope: "capo_appmonetization.types.request_scope.RequestScope"
    """Required. The environment: live or sandbox."""


# --- restJson1 ser/de ---
def _serialize_json(value: GetAppRevenueSummaryRequest) -> dict:
    out: dict = {}
    if "period" in value:
        out["period"] = value["period"]
    if "group_by" in value:
        import capo_appmonetization.types.revenue_summary_dimension

        out["groupBy"] = (
            capo_appmonetization.types.revenue_summary_dimension._serialize_json(
                value["group_by"]
            )
        )
    if "filter_by" in value:
        import capo_appmonetization.types.revenue_summary_filter_by

        out["filterBy"] = (
            capo_appmonetization.types.revenue_summary_filter_by._serialize_json(
                value["filter_by"]
            )
        )
    return out
