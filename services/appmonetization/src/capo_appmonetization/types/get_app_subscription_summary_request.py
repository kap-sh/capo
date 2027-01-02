"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetAppSubscriptionSummaryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.request_scope
    import capo_appmonetization.types.subscription_summary_dimension
    import capo_appmonetization.types.subscription_summary_filter_by


class GetAppSubscriptionSummaryRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    group_by: NotRequired[
        "capo_appmonetization.types.subscription_summary_dimension.SubscriptionSummaryDimension"
    ]
    """The breakdown dimension. Defaults to STATUS when omitted."""
    filter_by: NotRequired[
        "capo_appmonetization.types.subscription_summary_filter_by.SubscriptionSummaryFilterBy"
    ]
    """Filter constraints keyed by dimension. A filter dimension may differ from groupBy."""
    scope: "capo_appmonetization.types.request_scope.RequestScope"
    """Required. The environment: live or sandbox."""


# --- restJson1 ser/de ---
def _serialize_json(value: GetAppSubscriptionSummaryRequest) -> dict:
    out: dict = {}
    if "group_by" in value:
        import capo_appmonetization.types.subscription_summary_dimension

        out["groupBy"] = (
            capo_appmonetization.types.subscription_summary_dimension._serialize_json(
                value["group_by"]
            )
        )
    if "filter_by" in value:
        import capo_appmonetization.types.subscription_summary_filter_by

        out["filterBy"] = (
            capo_appmonetization.types.subscription_summary_filter_by._serialize_json(
                value["filter_by"]
            )
        )
    return out
