"""Generated from Smithy shape ``com.amazonaws.databrew#StatisticsConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_databrew.types.statistic_list
    import capo_databrew.types.statistic_override_list


class StatisticsConfiguration(TypedDict, closed=True):
    included_statistics: NotRequired["capo_databrew.types.statistic_list.StatisticList"]
    """<p>List of included evaluations. When the list is undefined, all supported evaluations will be included.</p>"""
    overrides: NotRequired[
        "capo_databrew.types.statistic_override_list.StatisticOverrideList"
    ]
    """<p>List of overrides for evaluations.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StatisticsConfiguration) -> dict:
    out: dict = {}
    if "included_statistics" in value:
        import capo_databrew.types.statistic_list

        out["IncludedStatistics"] = capo_databrew.types.statistic_list._serialize_json(
            value["included_statistics"]
        )
    if "overrides" in value:
        import capo_databrew.types.statistic_override_list

        out["Overrides"] = capo_databrew.types.statistic_override_list._serialize_json(
            value["overrides"]
        )
    return out


def _deserialize_json(data: dict) -> StatisticsConfiguration:
    out: StatisticsConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("IncludedStatistics") is not None:
        import capo_databrew.types.statistic_list

        out["included_statistics"] = (
            capo_databrew.types.statistic_list._deserialize_json(
                data["IncludedStatistics"]
            )
        )
    if data.get("Overrides") is not None:
        import capo_databrew.types.statistic_override_list

        out["overrides"] = (
            capo_databrew.types.statistic_override_list._deserialize_json(
                data["Overrides"]
            )
        )
    return out
