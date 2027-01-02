"""Generated from Smithy shape ``com.amazonaws.qconnect#GuardrailTopicConfig``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.guardrail_topic_definition
    import capo_qconnect.types.guardrail_topic_examples
    import capo_qconnect.types.guardrail_topic_name
    import capo_qconnect.types.guardrail_topic_type


class GuardrailTopicConfig(TypedDict, closed=True):
    name: "capo_qconnect.types.guardrail_topic_name.GuardrailTopicName"
    """<p>The name of the topic to deny.</p>"""
    definition: (
        "capo_qconnect.types.guardrail_topic_definition.GuardrailTopicDefinition"
    )
    """<p>A definition of the topic to deny.</p>"""
    examples: NotRequired[
        "capo_qconnect.types.guardrail_topic_examples.GuardrailTopicExamples"
    ]
    """<p>A list of prompts, each of which is an example of a prompt that can be categorized as belonging to the topic.</p>"""
    type: "capo_qconnect.types.guardrail_topic_type.GuardrailTopicType"
    """<p>Specifies to deny the topic.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailTopicConfig) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["definition"] = value["definition"]
    if "examples" in value:
        import capo_qconnect.types.guardrail_topic_examples

        out["examples"] = capo_qconnect.types.guardrail_topic_examples._serialize_json(
            value["examples"]
        )
    out["type"] = value["type"]
    return out


def _deserialize_json(data: dict) -> GuardrailTopicConfig:
    out: GuardrailTopicConfig = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("definition") is not None:
        out["definition"] = data["definition"]
    else:
        out["definition"] = ""
    if data.get("examples") is not None:
        import capo_qconnect.types.guardrail_topic_examples

        out["examples"] = (
            capo_qconnect.types.guardrail_topic_examples._deserialize_json(
                data["examples"]
            )
        )
    if data.get("type") is not None:
        out["type"] = data["type"]
    else:
        out["type"] = ""
    return out


def _redact_sensitive(value: GuardrailTopicConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "definition" in value:
        out["definition"] = "*** Sensitive Data Redacted ***"
    if "examples" in value:
        import capo_qconnect.types.guardrail_topic_examples

        out["examples"] = (
            capo_qconnect.types.guardrail_topic_examples._redact_sensitive(
                value["examples"]
            )
        )
    if "type" in value:
        out["type"] = "*** Sensitive Data Redacted ***"
    return out
