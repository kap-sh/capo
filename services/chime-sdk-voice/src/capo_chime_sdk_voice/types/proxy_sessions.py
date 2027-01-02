"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#ProxySessions``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.proxy_session

ProxySessions: TypeAlias = list["capo_chime_sdk_voice.types.proxy_session.ProxySession"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProxySessions:
    import capo_chime_sdk_voice.types.proxy_session

    out: ProxySessions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chime_sdk_voice.types.proxy_session._deserialize_json(item))
    return out


def _redact_sensitive(value: ProxySessions) -> list[Any]:
    import capo_chime_sdk_voice.types.proxy_session

    return [
        capo_chime_sdk_voice.types.proxy_session._redact_sensitive(item)
        for item in value
    ]
