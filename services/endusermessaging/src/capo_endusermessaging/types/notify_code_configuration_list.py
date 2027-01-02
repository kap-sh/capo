"""Generated from Smithy shape ``com.amazonaws.endusermessaging#NotifyCodeConfigurationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_endusermessaging.types.notify_code_configuration

NotifyCodeConfigurationList: TypeAlias = list[
    "capo_endusermessaging.types.notify_code_configuration.NotifyCodeConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NotifyCodeConfigurationList:
    import capo_endusermessaging.types.notify_code_configuration

    out: NotifyCodeConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_endusermessaging.types.notify_code_configuration._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: NotifyCodeConfigurationList) -> list[Any]:
    import capo_endusermessaging.types.notify_code_configuration

    return [
        capo_endusermessaging.types.notify_code_configuration._redact_sensitive(item)
        for item in value
    ]
