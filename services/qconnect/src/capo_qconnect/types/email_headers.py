"""Generated from Smithy shape ``com.amazonaws.qconnect#EmailHeaders``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.email_header

EmailHeaders: TypeAlias = list["capo_qconnect.types.email_header.EmailHeader"]


# --- restJson1 ser/de ---
def _serialize_json(value: EmailHeaders) -> list:
    import capo_qconnect.types.email_header

    out: list = []
    for item in value:
        out.append(capo_qconnect.types.email_header._serialize_json(item))
    return out


def _deserialize_json(data: list) -> EmailHeaders:
    import capo_qconnect.types.email_header

    out: EmailHeaders = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qconnect.types.email_header._deserialize_json(item))
    return out


def _redact_sensitive(value: EmailHeaders) -> list[Any]:
    import capo_qconnect.types.email_header

    return [capo_qconnect.types.email_header._redact_sensitive(item) for item in value]
