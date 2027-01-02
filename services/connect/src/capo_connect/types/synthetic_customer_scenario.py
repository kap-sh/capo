"""Generated from Smithy shape ``com.amazonaws.connect#SyntheticCustomerScenario``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.scenario_expected_outcome
    import capo_connect.types.scenario_goal
    import capo_connect.types.scenario_initial_query
    import capo_connect.types.scenario_known_inputs_list
    import capo_connect.types.scenario_name
    import capo_connect.types.scenario_stop_conditions


class SyntheticCustomerScenario(TypedDict, closed=True):
    name: NotRequired["capo_connect.types.scenario_name.ScenarioName"]
    """<p>The name of the scenario.</p>"""
    goal: NotRequired["capo_connect.types.scenario_goal.ScenarioGoal"]
    """<p>What the synthetic customer is trying to accomplish.</p>"""
    expected_outcome: NotRequired[
        "capo_connect.types.scenario_expected_outcome.ScenarioExpectedOutcome"
    ]
    """<p>The result that counts as a successful test.</p>"""
    initial_query: NotRequired[
        "capo_connect.types.scenario_initial_query.ScenarioInitialQuery"
    ]
    """<p>The opening message of the synthetic customer.</p>"""
    stop_conditions: NotRequired[
        "capo_connect.types.scenario_stop_conditions.ScenarioStopConditions"
    ]
    """<p>The limits that end the simulation if the expected outcome isn't reached.</p>"""
    known_inputs: NotRequired[
        "capo_connect.types.scenario_known_inputs_list.ScenarioKnownInputsList"
    ]
    """<p>The information that the synthetic customer knows and provides when asked, such as a reservation number. You can specify up to 20 inputs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SyntheticCustomerScenario) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "goal" in value:
        out["Goal"] = value["goal"]
    if "expected_outcome" in value:
        out["ExpectedOutcome"] = value["expected_outcome"]
    if "initial_query" in value:
        out["InitialQuery"] = value["initial_query"]
    if "stop_conditions" in value:
        import capo_connect.types.scenario_stop_conditions

        out["StopConditions"] = (
            capo_connect.types.scenario_stop_conditions._serialize_json(
                value["stop_conditions"]
            )
        )
    if "known_inputs" in value:
        import capo_connect.types.scenario_known_inputs_list

        out["KnownInputs"] = (
            capo_connect.types.scenario_known_inputs_list._serialize_json(
                value["known_inputs"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SyntheticCustomerScenario:
    out: SyntheticCustomerScenario = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Goal") is not None:
        out["goal"] = data["Goal"]
    if data.get("ExpectedOutcome") is not None:
        out["expected_outcome"] = data["ExpectedOutcome"]
    if data.get("InitialQuery") is not None:
        out["initial_query"] = data["InitialQuery"]
    if data.get("StopConditions") is not None:
        import capo_connect.types.scenario_stop_conditions

        out["stop_conditions"] = (
            capo_connect.types.scenario_stop_conditions._deserialize_json(
                data["StopConditions"]
            )
        )
    if data.get("KnownInputs") is not None:
        import capo_connect.types.scenario_known_inputs_list

        out["known_inputs"] = (
            capo_connect.types.scenario_known_inputs_list._deserialize_json(
                data["KnownInputs"]
            )
        )
    return out


def _redact_sensitive(value: SyntheticCustomerScenario) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "known_inputs" in value:
        import capo_connect.types.scenario_known_inputs_list

        out["known_inputs"] = (
            capo_connect.types.scenario_known_inputs_list._redact_sensitive(
                value["known_inputs"]
            )
        )
    return out
