"""Generated from Smithy shape ``com.amazonaws.codestarnotifications#ListNotificationRulesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codestar_notifications.types.list_notification_rules_filters
    import capo_codestar_notifications.types.max_results
    import capo_codestar_notifications.types.next_token


class ListNotificationRulesRequest(TypedDict, closed=True):
    filters: NotRequired[
        "capo_codestar_notifications.types.list_notification_rules_filters.ListNotificationRulesFilters"
    ]
    """<p>The filters to use to return information by service or resource type. For valid values, see <a>ListNotificationRulesFilter</a>.</p> <note> <p>A filter with the same name can appear more than once when used with OR statements. Filters with different names should be applied with AND statements.</p> </note>"""
    next_token: NotRequired["capo_codestar_notifications.types.next_token.NextToken"]
    """<p>An enumeration token that, when provided in a request, returns the next batch of the results.</p>"""
    max_results: NotRequired["capo_codestar_notifications.types.max_results.MaxResults"]
    """<p>A non-negative integer used to limit the number of returned results. The maximum number of results that can be returned is 100.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListNotificationRulesRequest) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_codestar_notifications.types.list_notification_rules_filters

        out["Filters"] = (
            capo_codestar_notifications.types.list_notification_rules_filters._serialize_json(
                value["filters"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
