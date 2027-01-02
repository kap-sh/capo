"""Generated from Smithy shape ``com.amazonaws.connect#ScenarioKnownInputsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.scenario_known_input

ScenarioKnownInputsList: TypeAlias = list[
    "capo_connect.types.scenario_known_input.ScenarioKnownInput"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ScenarioKnownInputsList) -> list:
    import capo_connect.types.scenario_known_input

    out: list = []
    for item in value:
        out.append(capo_connect.types.scenario_known_input._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ScenarioKnownInputsList:
    import capo_connect.types.scenario_known_input

    out: ScenarioKnownInputsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.scenario_known_input._deserialize_json(item))
    return out


def _redact_sensitive(value: ScenarioKnownInputsList) -> list[Any]:
    import capo_connect.types.scenario_known_input

    return [
        capo_connect.types.scenario_known_input._redact_sensitive(item)
        for item in value
    ]
