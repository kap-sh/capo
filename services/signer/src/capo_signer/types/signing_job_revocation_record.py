"""Generated from Smithy shape ``com.amazonaws.signer#SigningJobRevocationRecord``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_signer.types.string
    import capo_signer.types.timestamp


class SigningJobRevocationRecord(TypedDict, closed=True):
    reason: NotRequired["capo_signer.types.string.String"]
    """<p>A caller-supplied reason for revocation.</p>"""
    revoked_at: NotRequired["capo_signer.types.timestamp.Timestamp"]
    """<p>The time of revocation.</p>"""
    revoked_by: NotRequired["capo_signer.types.string.String"]
    """<p>The identity of the revoker.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SigningJobRevocationRecord:
    out: SigningJobRevocationRecord = {}  # type: ignore[typeddict-item]
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    if data.get("revokedAt") is not None:
        import capo_signer.types.timestamp

        out["revoked_at"] = capo_signer.types.timestamp._deserialize_json(
            data["revokedAt"]
        )
    if data.get("revokedBy") is not None:
        out["revoked_by"] = data["revokedBy"]
    return out
