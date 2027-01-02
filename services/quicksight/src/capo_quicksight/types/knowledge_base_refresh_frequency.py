"""Generated from Smithy shape ``com.amazonaws.quicksight#KnowledgeBaseRefreshFrequency``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.kb_refresh_interval
    import capo_quicksight.types.knowledge_base_schedule_refresh_on_entity


class KnowledgeBaseRefreshFrequency(TypedDict, closed=True):
    interval: "capo_quicksight.types.kb_refresh_interval.KbRefreshInterval"
    """<p>The interval at which the schedule refreshes the knowledge base. Valid values include:</p> <ul> <li> <p> <code>DAILY</code> – The schedule refreshes the knowledge base once each day.</p> </li> <li> <p> <code>WEEKLY</code> – The schedule refreshes the knowledge base once each week, on the day that you specify in <code>RefreshOnDay.DayOfWeek</code>.</p> </li> <li> <p> <code>MONTHLY</code> – The schedule refreshes the knowledge base once each month, on the day that you specify in <code>RefreshOnDay.DayOfMonth</code>.</p> </li> <li> <p> <code>HOURLY</code> – The schedule refreshes the knowledge base once each hour. Available only if your account is enabled for hourly refresh. Otherwise, the request fails with an <code>InvalidParameterValueException</code>.</p> </li> </ul> <p>For <code>DAILY</code>, <code>WEEKLY</code>, and <code>MONTHLY</code> intervals, the service chooses the time of day at which the refresh runs. You can't specify the time of day.</p>"""
    refresh_on_day: NotRequired[
        "capo_quicksight.types.knowledge_base_schedule_refresh_on_entity.KnowledgeBaseScheduleRefreshOnEntity"
    ]
    """<p>The day on which the refresh runs. This parameter is required for a <code>WEEKLY</code> or <code>MONTHLY</code> interval: specify the day of the week for <code>WEEKLY</code> or the day of the month for <code>MONTHLY</code>. If you don't specify it for one of these intervals, the request fails. This parameter isn't used for a <code>DAILY</code> or <code>HOURLY</code> interval.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: KnowledgeBaseRefreshFrequency) -> dict:
    out: dict = {}
    import capo_quicksight.types.kb_refresh_interval

    out["Interval"] = capo_quicksight.types.kb_refresh_interval._serialize_json(
        value["interval"]
    )
    if "refresh_on_day" in value:
        import capo_quicksight.types.knowledge_base_schedule_refresh_on_entity

        out["RefreshOnDay"] = (
            capo_quicksight.types.knowledge_base_schedule_refresh_on_entity._serialize_json(
                value["refresh_on_day"]
            )
        )
    return out


def _deserialize_json(data: dict) -> KnowledgeBaseRefreshFrequency:
    out: KnowledgeBaseRefreshFrequency = {}  # type: ignore[typeddict-item]
    if data.get("Interval") is not None:
        import capo_quicksight.types.kb_refresh_interval

        out["interval"] = capo_quicksight.types.kb_refresh_interval._deserialize_json(
            data["Interval"]
        )
    else:
        import typing

        out["interval"] = typing.cast(
            "capo_quicksight.types.kb_refresh_interval.KbRefreshInterval", ""
        )
    if data.get("RefreshOnDay") is not None:
        import capo_quicksight.types.knowledge_base_schedule_refresh_on_entity

        out["refresh_on_day"] = (
            capo_quicksight.types.knowledge_base_schedule_refresh_on_entity._deserialize_json(
                data["RefreshOnDay"]
            )
        )
    return out
