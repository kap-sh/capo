"""Generated from Smithy shape ``com.amazonaws.connect#ScenarioKnownInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.scenario_known_input_name
    import capo_connect.types.scenario_known_input_value


class ScenarioKnownInput(TypedDict, closed=True):
    input_name: "capo_connect.types.scenario_known_input_name.ScenarioKnownInputName"
    """<p>The name of the input, for example <code>ReservationId</code>.</p>"""
    input_value: "capo_connect.types.scenario_known_input_value.ScenarioKnownInputValue"
    """<p>The value of the input.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ScenarioKnownInput) -> dict:
    out: dict = {}
    out["InputName"] = value["input_name"]
    out["InputValue"] = value["input_value"]
    return out


def _deserialize_json(data: dict) -> ScenarioKnownInput:
    out: ScenarioKnownInput = {}  # type: ignore[typeddict-item]
    if data.get("InputName") is not None:
        out["input_name"] = data["InputName"]
    else:
        out["input_name"] = ""
    if data.get("InputValue") is not None:
        out["input_value"] = data["InputValue"]
    else:
        out["input_value"] = ""
    return out


def _redact_sensitive(value: ScenarioKnownInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "input_name" in value:
        out["input_name"] = "*** Sensitive Data Redacted ***"
    if "input_value" in value:
        out["input_value"] = "*** Sensitive Data Redacted ***"
    return out
