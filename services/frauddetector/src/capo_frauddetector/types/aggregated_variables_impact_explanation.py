"""Generated from Smithy shape ``com.amazonaws.frauddetector#AggregatedVariablesImpactExplanation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.float
    import capo_frauddetector.types.list_of_strings
    import capo_frauddetector.types.string


class AggregatedVariablesImpactExplanation(TypedDict, closed=True):
    event_variable_names: NotRequired[
        "capo_frauddetector.types.list_of_strings.ListOfStrings"
    ]
    """<p> The names of all the event variables that were used to derive the aggregated variables. </p>"""
    relative_impact: NotRequired["capo_frauddetector.types.string.string"]
    """<p> The relative impact of the aggregated variables in terms of magnitude on the prediction scores. </p>"""
    log_odds_impact: NotRequired["capo_frauddetector.types.float.float"]
    """<p> The raw, uninterpreted value represented as log-odds of the fraud. These values are usually between -10 to +10, but range from -infinity to +infinity.</p> <ul> <li> <p>A positive value indicates that the variables drove the risk score up.</p> </li> <li> <p>A negative value indicates that the variables drove the risk score down.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AggregatedVariablesImpactExplanation:
    out: AggregatedVariablesImpactExplanation = {}  # type: ignore[typeddict-item]
    if data.get("eventVariableNames") is not None:
        import capo_frauddetector.types.list_of_strings

        out["event_variable_names"] = (
            capo_frauddetector.types.list_of_strings._deserialize_aws_json_1_1(
                data["eventVariableNames"]
            )
        )
    if data.get("relativeImpact") is not None:
        out["relative_impact"] = data["relativeImpact"]
    if data.get("logOddsImpact") is not None:
        out["log_odds_impact"] = float(data["logOddsImpact"])
    return out
