"""Generated from Smithy shape ``com.amazonaws.qconnect#GuardrailContentFiltersConfig``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.guardrail_content_filter_config

GuardrailContentFiltersConfig: TypeAlias = list[
    "capo_qconnect.types.guardrail_content_filter_config.GuardrailContentFilterConfig"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailContentFiltersConfig) -> list:
    import capo_qconnect.types.guardrail_content_filter_config

    out: list = []
    for item in value:
        out.append(
            capo_qconnect.types.guardrail_content_filter_config._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> GuardrailContentFiltersConfig:
    import capo_qconnect.types.guardrail_content_filter_config

    out: GuardrailContentFiltersConfig = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_qconnect.types.guardrail_content_filter_config._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: GuardrailContentFiltersConfig) -> list[Any]:
    import capo_qconnect.types.guardrail_content_filter_config

    return [
        capo_qconnect.types.guardrail_content_filter_config._redact_sensitive(item)
        for item in value
    ]
