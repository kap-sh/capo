"""Generated from Smithy shape ``com.amazonaws.qconnect#GuardrailTopicsConfig``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.guardrail_topic_config

GuardrailTopicsConfig: TypeAlias = list[
    "capo_qconnect.types.guardrail_topic_config.GuardrailTopicConfig"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailTopicsConfig) -> list:
    import capo_qconnect.types.guardrail_topic_config

    out: list = []
    for item in value:
        out.append(capo_qconnect.types.guardrail_topic_config._serialize_json(item))
    return out


def _deserialize_json(data: list) -> GuardrailTopicsConfig:
    import capo_qconnect.types.guardrail_topic_config

    out: GuardrailTopicsConfig = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qconnect.types.guardrail_topic_config._deserialize_json(item))
    return out


def _redact_sensitive(value: GuardrailTopicsConfig) -> list[Any]:
    import capo_qconnect.types.guardrail_topic_config

    return [
        capo_qconnect.types.guardrail_topic_config._redact_sensitive(item)
        for item in value
    ]
