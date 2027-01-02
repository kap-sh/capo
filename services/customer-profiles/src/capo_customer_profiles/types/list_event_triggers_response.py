"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ListEventTriggersResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.event_trigger_summary_list
    import capo_customer_profiles.types.token


class ListEventTriggersResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_customer_profiles.types.event_trigger_summary_list.EventTriggerSummaryList"
    ]
    """<p>The list of Event Triggers.</p>"""
    next_token: NotRequired["capo_customer_profiles.types.token.token"]
    """<p>The pagination token from the previous call to ListEventTriggers.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEventTriggersResponse:
    out: ListEventTriggersResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_customer_profiles.types.event_trigger_summary_list

        out["items"] = (
            capo_customer_profiles.types.event_trigger_summary_list._deserialize_json(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(value: ListEventTriggersResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "items" in value:
        out["items"] = "*** Sensitive Data Redacted ***"
    return out
