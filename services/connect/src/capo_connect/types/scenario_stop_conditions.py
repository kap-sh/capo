"""Generated from Smithy shape ``com.amazonaws.connect#ScenarioStopConditions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.scenario_max_turns


class ScenarioStopConditions(TypedDict, closed=True):
    max_turns: NotRequired["capo_connect.types.scenario_max_turns.ScenarioMaxTurns"]
    """<p>The maximum number of exchanges between the synthetic customer and your flow. If you don't specify a value, the default is 50.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ScenarioStopConditions) -> dict:
    out: dict = {}
    if "max_turns" in value:
        out["MaxTurns"] = value["max_turns"]
    return out


def _deserialize_json(data: dict) -> ScenarioStopConditions:
    out: ScenarioStopConditions = {}  # type: ignore[typeddict-item]
    if data.get("MaxTurns") is not None:
        out["max_turns"] = data["MaxTurns"]
    return out
