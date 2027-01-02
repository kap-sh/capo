"""Generated from Smithy shape ``com.amazonaws.applicationsignals#ListEntityEventsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_application_signals.types.change_events
    import capo_application_signals.types.next_token


class ListEntityEventsOutput(TypedDict, closed=True):
    start_time: "datetime.datetime"
    """<p>The start of the time period that the returned change events apply to. When used in a raw HTTP Query API, it is formatted as epoch time in seconds. For example: <code>1698778057</code> </p>"""
    end_time: "datetime.datetime"
    """<p>The end of the time period that the returned change events apply to. When used in a raw HTTP Query API, it is formatted as epoch time in seconds. For example: <code>1698778057</code> </p>"""
    change_events: "capo_application_signals.types.change_events.ChangeEvents"
    """<p>An array of structures, where each structure contains information about one change event that occurred for the specified entity during the requested time period.</p>"""
    next_token: NotRequired["capo_application_signals.types.next_token.NextToken"]
    """<p>Include this value in your next use of this API to get the next set of change events.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEntityEventsOutput:
    out: ListEntityEventsOutput = {}  # type: ignore[typeddict-item]
    if data.get("StartTime") is not None:
        import capo_application_signals.types._prelude.timestamp

        out["start_time"] = (
            capo_application_signals.types._prelude.timestamp._deserialize_json(
                data["StartTime"]
            )
        )
    else:
        import datetime

        out["start_time"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("EndTime") is not None:
        import capo_application_signals.types._prelude.timestamp

        out["end_time"] = (
            capo_application_signals.types._prelude.timestamp._deserialize_json(
                data["EndTime"]
            )
        )
    else:
        import datetime

        out["end_time"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("ChangeEvents") is not None:
        import capo_application_signals.types.change_events

        out["change_events"] = (
            capo_application_signals.types.change_events._deserialize_json(
                data["ChangeEvents"]
            )
        )
    else:
        out["change_events"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
