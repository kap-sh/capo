"""Generated from Smithy shape ``com.amazonaws.macie2#SessionContextAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__boolean
    import capo_macie2.types.__timestamp_iso8601


class SessionContextAttributes(TypedDict, closed=True):
    creation_date: NotRequired[
        "capo_macie2.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The date and time, in UTC and ISO 8601 format, when the credentials were issued.</p>"""
    mfa_authenticated: NotRequired["capo_macie2.types.__boolean.__boolean"]
    """<p>Specifies whether the credentials were authenticated with a multi-factor authentication (MFA) device.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SessionContextAttributes:
    out: SessionContextAttributes = {}  # type: ignore[typeddict-item]
    if data.get("creationDate") is not None:
        import capo_macie2.types.__timestamp_iso8601

        out["creation_date"] = capo_macie2.types.__timestamp_iso8601._deserialize_json(
            data["creationDate"]
        )
    if data.get("mfaAuthenticated") is not None:
        out["mfa_authenticated"] = data["mfaAuthenticated"]
    return out
