"""Generated from Smithy shape ``com.amazonaws.applicationsignals#ListServiceLevelObjectivesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_signals.types.next_token
    import capo_application_signals.types.service_level_objective_summaries


class ListServiceLevelObjectivesOutput(TypedDict, closed=True):
    slo_summaries: NotRequired[
        "capo_application_signals.types.service_level_objective_summaries.ServiceLevelObjectiveSummaries"
    ]
    """<p>An array of structures, where each structure contains information about one SLO.</p>"""
    next_token: NotRequired["capo_application_signals.types.next_token.NextToken"]
    """<p>Include this value in your next use of this API to get next set of service level objectives.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListServiceLevelObjectivesOutput:
    out: ListServiceLevelObjectivesOutput = {}  # type: ignore[typeddict-item]
    if data.get("SloSummaries") is not None:
        import capo_application_signals.types.service_level_objective_summaries

        out["slo_summaries"] = (
            capo_application_signals.types.service_level_objective_summaries._deserialize_json(
                data["SloSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
