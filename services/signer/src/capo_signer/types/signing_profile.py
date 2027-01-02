"""Generated from Smithy shape ``com.amazonaws.signer#SigningProfile``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_signer.types.arn
    import capo_signer.types.display_name
    import capo_signer.types.platform_id
    import capo_signer.types.profile_name
    import capo_signer.types.profile_version
    import capo_signer.types.signature_validity_period
    import capo_signer.types.signing_material
    import capo_signer.types.signing_parameters
    import capo_signer.types.signing_profile_status
    import capo_signer.types.string
    import capo_signer.types.tag_map


class SigningProfile(TypedDict, closed=True):
    profile_name: NotRequired["capo_signer.types.profile_name.ProfileName"]
    """<p>The name of the signing profile.</p>"""
    profile_version: NotRequired["capo_signer.types.profile_version.ProfileVersion"]
    """<p>The version of a signing profile.</p>"""
    profile_version_arn: NotRequired["capo_signer.types.arn.Arn"]
    """<p>The ARN of a signing profile, including the profile version.</p>"""
    signing_material: NotRequired["capo_signer.types.signing_material.SigningMaterial"]
    """<p>The ACM certificate that is available for use by a signing profile.</p>"""
    signature_validity_period: NotRequired[
        "capo_signer.types.signature_validity_period.SignatureValidityPeriod"
    ]
    """<p>The validity period for a signing job created using this signing profile.</p>"""
    platform_id: NotRequired["capo_signer.types.platform_id.PlatformId"]
    """<p>The ID of a platform that is available for use by a signing profile.</p>"""
    platform_display_name: NotRequired["capo_signer.types.display_name.DisplayName"]
    """<p>The name of the signing platform.</p>"""
    signing_parameters: NotRequired[
        "capo_signer.types.signing_parameters.SigningParameters"
    ]
    """<p>The parameters that are available for use by a Signer user.</p>"""
    status: NotRequired["capo_signer.types.signing_profile_status.SigningProfileStatus"]
    """<p>The status of a signing profile.</p>"""
    arn: NotRequired["capo_signer.types.string.String"]
    """<p>The Amazon Resource Name (ARN) for the signing profile.</p>"""
    tags: NotRequired["capo_signer.types.tag_map.TagMap"]
    """<p>A list of tags associated with the signing profile.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SigningProfile:
    out: SigningProfile = {}  # type: ignore[typeddict-item]
    if data.get("profileName") is not None:
        out["profile_name"] = data["profileName"]
    if data.get("profileVersion") is not None:
        out["profile_version"] = data["profileVersion"]
    if data.get("profileVersionArn") is not None:
        out["profile_version_arn"] = data["profileVersionArn"]
    if data.get("signingMaterial") is not None:
        import capo_signer.types.signing_material

        out["signing_material"] = capo_signer.types.signing_material._deserialize_json(
            data["signingMaterial"]
        )
    if data.get("signatureValidityPeriod") is not None:
        import capo_signer.types.signature_validity_period

        out["signature_validity_period"] = (
            capo_signer.types.signature_validity_period._deserialize_json(
                data["signatureValidityPeriod"]
            )
        )
    if data.get("platformId") is not None:
        out["platform_id"] = data["platformId"]
    if data.get("platformDisplayName") is not None:
        out["platform_display_name"] = data["platformDisplayName"]
    if data.get("signingParameters") is not None:
        import capo_signer.types.signing_parameters

        out["signing_parameters"] = (
            capo_signer.types.signing_parameters._deserialize_json(
                data["signingParameters"]
            )
        )
    if data.get("status") is not None:
        import capo_signer.types.signing_profile_status

        out["status"] = capo_signer.types.signing_profile_status._deserialize_json(
            data["status"]
        )
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("tags") is not None:
        import capo_signer.types.tag_map

        out["tags"] = capo_signer.types.tag_map._deserialize_json(data["tags"])
    return out
