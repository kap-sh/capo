"""Generated from Smithy shape ``com.amazonaws.quicksight#ForecastScenario``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.what_if_point_scenario
    import capo_quicksight.types.what_if_range_scenario


class ForecastScenario(TypedDict, closed=True):
    what_if_point_scenario: NotRequired[
        "capo_quicksight.types.what_if_point_scenario.WhatIfPointScenario"
    ]
    """<p>The what-if analysis forecast setup with the target date.</p>"""
    what_if_range_scenario: NotRequired[
        "capo_quicksight.types.what_if_range_scenario.WhatIfRangeScenario"
    ]
    """<p>The what-if analysis forecast setup with the date range.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ForecastScenario) -> dict:
    out: dict = {}
    if "what_if_point_scenario" in value:
        import capo_quicksight.types.what_if_point_scenario

        out["WhatIfPointScenario"] = (
            capo_quicksight.types.what_if_point_scenario._serialize_json(
                value["what_if_point_scenario"]
            )
        )
    if "what_if_range_scenario" in value:
        import capo_quicksight.types.what_if_range_scenario

        out["WhatIfRangeScenario"] = (
            capo_quicksight.types.what_if_range_scenario._serialize_json(
                value["what_if_range_scenario"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ForecastScenario:
    out: ForecastScenario = {}  # type: ignore[typeddict-item]
    if data.get("WhatIfPointScenario") is not None:
        import capo_quicksight.types.what_if_point_scenario

        out["what_if_point_scenario"] = (
            capo_quicksight.types.what_if_point_scenario._deserialize_json(
                data["WhatIfPointScenario"]
            )
        )
    if data.get("WhatIfRangeScenario") is not None:
        import capo_quicksight.types.what_if_range_scenario

        out["what_if_range_scenario"] = (
            capo_quicksight.types.what_if_range_scenario._deserialize_json(
                data["WhatIfRangeScenario"]
            )
        )
    return out
