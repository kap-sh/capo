"""Generated from Smithy shape ``com.amazonaws.signer#SigningProfileRevocationRecord``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_signer.types.string
    import capo_signer.types.timestamp


class SigningProfileRevocationRecord(TypedDict, closed=True):
    revocation_effective_from: NotRequired["capo_signer.types.timestamp.Timestamp"]
    """<p>The time when revocation becomes effective.</p>"""
    revoked_at: NotRequired["capo_signer.types.timestamp.Timestamp"]
    """<p>The time when the signing profile was revoked.</p>"""
    revoked_by: NotRequired["capo_signer.types.string.String"]
    """<p>The identity of the revoker.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SigningProfileRevocationRecord:
    out: SigningProfileRevocationRecord = {}  # type: ignore[typeddict-item]
    if data.get("revocationEffectiveFrom") is not None:
        import capo_signer.types.timestamp

        out["revocation_effective_from"] = (
            capo_signer.types.timestamp._deserialize_json(
                data["revocationEffectiveFrom"]
            )
        )
    if data.get("revokedAt") is not None:
        import capo_signer.types.timestamp

        out["revoked_at"] = capo_signer.types.timestamp._deserialize_json(
            data["revokedAt"]
        )
    if data.get("revokedBy") is not None:
        out["revoked_by"] = data["revokedBy"]
    return out
