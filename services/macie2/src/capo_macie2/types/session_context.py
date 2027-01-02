"""Generated from Smithy shape ``com.amazonaws.macie2#SessionContext``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.session_context_attributes
    import capo_macie2.types.session_issuer


class SessionContext(TypedDict, closed=True):
    attributes: NotRequired[
        "capo_macie2.types.session_context_attributes.SessionContextAttributes"
    ]
    """<p>The date and time when the credentials were issued, and whether the credentials were authenticated with a multi-factor authentication (MFA) device.</p>"""
    session_issuer: NotRequired["capo_macie2.types.session_issuer.SessionIssuer"]
    """<p>The source and type of credentials that were issued to the entity.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SessionContext:
    out: SessionContext = {}  # type: ignore[typeddict-item]
    if data.get("attributes") is not None:
        import capo_macie2.types.session_context_attributes

        out["attributes"] = (
            capo_macie2.types.session_context_attributes._deserialize_json(
                data["attributes"]
            )
        )
    if data.get("sessionIssuer") is not None:
        import capo_macie2.types.session_issuer

        out["session_issuer"] = capo_macie2.types.session_issuer._deserialize_json(
            data["sessionIssuer"]
        )
    return out
