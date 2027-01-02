"""Generated from Smithy shape ``com.amazonaws.frauddetector#VariableImpactExplanation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.float
    import capo_frauddetector.types.string


class VariableImpactExplanation(TypedDict, closed=True):
    event_variable_name: NotRequired["capo_frauddetector.types.string.string"]
    """<p> The event variable name. </p>"""
    relative_impact: NotRequired["capo_frauddetector.types.string.string"]
    """<p> The event variable's relative impact in terms of magnitude on the prediction scores. The relative impact values consist of a numerical rating (0-5, 5 being the highest) and direction (increased/decreased) impact of the fraud risk. </p>"""
    log_odds_impact: NotRequired["capo_frauddetector.types.float.float"]
    """<p> The raw, uninterpreted value represented as log-odds of the fraud. These values are usually between -10 to +10, but range from - infinity to + infinity.</p> <ul> <li> <p>A positive value indicates that the variable drove the risk score up.</p> </li> <li> <p>A negative value indicates that the variable drove the risk score down.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> VariableImpactExplanation:
    out: VariableImpactExplanation = {}  # type: ignore[typeddict-item]
    if data.get("eventVariableName") is not None:
        out["event_variable_name"] = data["eventVariableName"]
    if data.get("relativeImpact") is not None:
        out["relative_impact"] = data["relativeImpact"]
    if data.get("logOddsImpact") is not None:
        out["log_odds_impact"] = float(data["logOddsImpact"])
    return out
