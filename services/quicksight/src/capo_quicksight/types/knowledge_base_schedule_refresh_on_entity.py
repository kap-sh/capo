"""Generated from Smithy shape ``com.amazonaws.quicksight#KnowledgeBaseScheduleRefreshOnEntity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.kb_day_of_week
    import capo_quicksight.types.knowledge_base_schedule_refresh_on_entity_day_of_month_string


class KnowledgeBaseScheduleRefreshOnEntity(TypedDict, closed=True):
    day_of_week: NotRequired["capo_quicksight.types.kb_day_of_week.KbDayOfWeek"]
    """<p>The day of the week on which a weekly refresh runs.</p>"""
    day_of_month: NotRequired[
        "capo_quicksight.types.knowledge_base_schedule_refresh_on_entity_day_of_month_string.KnowledgeBaseScheduleRefreshOnEntityDayOfMonthString"
    ]
    """<p>The day of the month on which a monthly refresh runs. Valid values include:</p> <ul> <li> <p> <code>1</code> through <code>28</code> – The refresh runs on that day of each month.</p> </li> <li> <p> <code>LAST_DAY_OF_MONTH</code> – The refresh runs on the last day of each month.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: KnowledgeBaseScheduleRefreshOnEntity) -> dict:
    out: dict = {}
    if "day_of_week" in value:
        import capo_quicksight.types.kb_day_of_week

        out["DayOfWeek"] = capo_quicksight.types.kb_day_of_week._serialize_json(
            value["day_of_week"]
        )
    if "day_of_month" in value:
        out["DayOfMonth"] = value["day_of_month"]
    return out


def _deserialize_json(data: dict) -> KnowledgeBaseScheduleRefreshOnEntity:
    out: KnowledgeBaseScheduleRefreshOnEntity = {}  # type: ignore[typeddict-item]
    if data.get("DayOfWeek") is not None:
        import capo_quicksight.types.kb_day_of_week

        out["day_of_week"] = capo_quicksight.types.kb_day_of_week._deserialize_json(
            data["DayOfWeek"]
        )
    if data.get("DayOfMonth") is not None:
        out["day_of_month"] = data["DayOfMonth"]
    return out
