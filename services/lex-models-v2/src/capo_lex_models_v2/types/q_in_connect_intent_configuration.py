"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#QInConnectIntentConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.q_in_connect_assistant_configuration


class QInConnectIntentConfiguration(TypedDict, closed=True):
    q_in_connect_assistant_configuration: NotRequired[
        "capo_lex_models_v2.types.q_in_connect_assistant_configuration.QInConnectAssistantConfiguration"
    ]
    """<p>The Qinconnect assistant configuration details of the Qinconnect intent.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: QInConnectIntentConfiguration) -> dict:
    out: dict = {}
    if "q_in_connect_assistant_configuration" in value:
        import capo_lex_models_v2.types.q_in_connect_assistant_configuration

        out["qInConnectAssistantConfiguration"] = (
            capo_lex_models_v2.types.q_in_connect_assistant_configuration._serialize_json(
                value["q_in_connect_assistant_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> QInConnectIntentConfiguration:
    out: QInConnectIntentConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("qInConnectAssistantConfiguration") is not None:
        import capo_lex_models_v2.types.q_in_connect_assistant_configuration

        out["q_in_connect_assistant_configuration"] = (
            capo_lex_models_v2.types.q_in_connect_assistant_configuration._deserialize_json(
                data["qInConnectAssistantConfiguration"]
            )
        )
    return out
