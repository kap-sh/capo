"""Generated from Smithy shape ``com.amazonaws.signer#PutSigningProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_signer.types.arn
    import capo_signer.types.profile_version
    import capo_signer.types.string


class PutSigningProfileResponse(TypedDict, closed=True):
    arn: NotRequired["capo_signer.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the signing profile created.</p>"""
    profile_version: NotRequired["capo_signer.types.profile_version.ProfileVersion"]
    """<p>The version of the signing profile being created.</p>"""
    profile_version_arn: NotRequired["capo_signer.types.arn.Arn"]
    """<p>The signing profile ARN, including the profile version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutSigningProfileResponse:
    out: PutSigningProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("profileVersion") is not None:
        out["profile_version"] = data["profileVersion"]
    if data.get("profileVersionArn") is not None:
        out["profile_version_arn"] = data["profileVersionArn"]
    return out
