"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#BestOutreachWindow``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.day_of_week
    import capo_partnercentral_selling.types.utc_time_of_day


class BestOutreachWindow(TypedDict, closed=True):
    day: "capo_partnercentral_selling.types.day_of_week.DayOfWeek"
    """<p>The day of the week that this outreach window applies to. Valid values are <code>MONDAY</code>, <code>TUESDAY</code>, <code>WEDNESDAY</code>, <code>THURSDAY</code>, <code>FRIDAY</code>, <code>SATURDAY</code>, and <code>SUNDAY</code>.</p>"""
    start_time_utc: "capo_partnercentral_selling.types.utc_time_of_day.UtcTimeOfDay"
    """<p>The inclusive start of the outreach window, in Coordinated Universal Time (UTC), in 24-hour <code>HH:mm</code> format.</p>"""
    end_time_utc: "capo_partnercentral_selling.types.utc_time_of_day.UtcTimeOfDay"
    """<p>The exclusive end of the outreach window, in Coordinated Universal Time (UTC), in 24-hour <code>HH:mm</code> format.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BestOutreachWindow) -> dict:
    out: dict = {}
    import capo_partnercentral_selling.types.day_of_week

    out["Day"] = capo_partnercentral_selling.types.day_of_week._serialize_aws_json_1_0(
        value["day"]
    )
    out["StartTimeUtc"] = value["start_time_utc"]
    out["EndTimeUtc"] = value["end_time_utc"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> BestOutreachWindow:
    out: BestOutreachWindow = {}  # type: ignore[typeddict-item]
    if data.get("Day") is not None:
        import capo_partnercentral_selling.types.day_of_week

        out["day"] = (
            capo_partnercentral_selling.types.day_of_week._deserialize_aws_json_1_0(
                data["Day"]
            )
        )
    else:
        import typing

        out["day"] = typing.cast(
            "capo_partnercentral_selling.types.day_of_week.DayOfWeek", ""
        )
    if data.get("StartTimeUtc") is not None:
        out["start_time_utc"] = data["StartTimeUtc"]
    else:
        out["start_time_utc"] = ""
    if data.get("EndTimeUtc") is not None:
        out["end_time_utc"] = data["EndTimeUtc"]
    else:
        out["end_time_utc"] = ""
    return out
