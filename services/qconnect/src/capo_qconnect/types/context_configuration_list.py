"""Generated from Smithy shape ``com.amazonaws.qconnect#ContextConfigurationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.context_configuration_entry

ContextConfigurationList: TypeAlias = list[
    "capo_qconnect.types.context_configuration_entry.ContextConfigurationEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContextConfigurationList) -> list:
    import capo_qconnect.types.context_configuration_entry

    out: list = []
    for item in value:
        out.append(
            capo_qconnect.types.context_configuration_entry._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> ContextConfigurationList:
    import capo_qconnect.types.context_configuration_entry

    out: ContextConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_qconnect.types.context_configuration_entry._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: ContextConfigurationList) -> list[Any]:
    import capo_qconnect.types.context_configuration_entry

    return [
        capo_qconnect.types.context_configuration_entry._redact_sensitive(item)
        for item in value
    ]
