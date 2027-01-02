"""Generated from Smithy shape ``com.amazonaws.connect#SyntheticCustomerConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.nullable_boolean
    import capo_connect.types.synthetic_customer_persona
    import capo_connect.types.synthetic_customer_scenario


class SyntheticCustomerConfiguration(TypedDict, closed=True):
    enabled: "capo_connect.types.nullable_boolean.NullableBoolean"
    """<p>Specifies whether the test case runs with the AI-driven synthetic customer. If you set this to <code>true</code>, the synthetic customer interacts with your flow, and you must include a <code>Persona</code> with a <code>Name</code>, and a <code>Scenario</code> with a <code>Name</code>, <code>Goal</code>, and <code>ExpectedOutcome</code>, before you publish the test case. If you set this to <code>false</code>, the test case runs from its observations. Your <code>Persona</code> and <code>Scenario</code> remain part of the test case, so you can turn the synthetic customer back on later, but they aren't used in the test.</p>"""
    persona: NotRequired[
        "capo_connect.types.synthetic_customer_persona.SyntheticCustomerPersona"
    ]
    """<p>Who the synthetic customer is.</p>"""
    scenario: NotRequired[
        "capo_connect.types.synthetic_customer_scenario.SyntheticCustomerScenario"
    ]
    """<p>The situation and goal of the synthetic customer.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SyntheticCustomerConfiguration) -> dict:
    out: dict = {}
    out["Enabled"] = value["enabled"]
    if "persona" in value:
        import capo_connect.types.synthetic_customer_persona

        out["Persona"] = capo_connect.types.synthetic_customer_persona._serialize_json(
            value["persona"]
        )
    if "scenario" in value:
        import capo_connect.types.synthetic_customer_scenario

        out["Scenario"] = (
            capo_connect.types.synthetic_customer_scenario._serialize_json(
                value["scenario"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SyntheticCustomerConfiguration:
    out: SyntheticCustomerConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    else:
        out["enabled"] = False
    if data.get("Persona") is not None:
        import capo_connect.types.synthetic_customer_persona

        out["persona"] = (
            capo_connect.types.synthetic_customer_persona._deserialize_json(
                data["Persona"]
            )
        )
    if data.get("Scenario") is not None:
        import capo_connect.types.synthetic_customer_scenario

        out["scenario"] = (
            capo_connect.types.synthetic_customer_scenario._deserialize_json(
                data["Scenario"]
            )
        )
    return out


def _redact_sensitive(value: SyntheticCustomerConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "scenario" in value:
        import capo_connect.types.synthetic_customer_scenario

        out["scenario"] = (
            capo_connect.types.synthetic_customer_scenario._redact_sensitive(
                value["scenario"]
            )
        )
    return out
