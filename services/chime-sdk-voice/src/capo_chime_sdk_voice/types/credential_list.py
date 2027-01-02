"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#CredentialList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.credential

CredentialList: TypeAlias = list["capo_chime_sdk_voice.types.credential.Credential"]


# --- restJson1 ser/de ---
def _serialize_json(value: CredentialList) -> list:
    import capo_chime_sdk_voice.types.credential

    out: list = []
    for item in value:
        out.append(capo_chime_sdk_voice.types.credential._serialize_json(item))
    return out


def _redact_sensitive(value: CredentialList) -> list[Any]:
    import capo_chime_sdk_voice.types.credential

    return [
        capo_chime_sdk_voice.types.credential._redact_sensitive(item) for item in value
    ]
