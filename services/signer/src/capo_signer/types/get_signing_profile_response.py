"""Generated from Smithy shape ``com.amazonaws.signer#GetSigningProfileResponse``."""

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
    import capo_signer.types.signing_platform_overrides
    import capo_signer.types.signing_profile_revocation_record
    import capo_signer.types.signing_profile_status
    import capo_signer.types.string
    import capo_signer.types.tag_map


class GetSigningProfileResponse(TypedDict, closed=True):
    profile_name: NotRequired["capo_signer.types.profile_name.ProfileName"]
    """<p>The name of the target signing profile.</p>"""
    profile_version: NotRequired["capo_signer.types.profile_version.ProfileVersion"]
    """<p>The current version of the signing profile.</p>"""
    profile_version_arn: NotRequired["capo_signer.types.arn.Arn"]
    """<p>The signing profile ARN, including the profile version.</p>"""
    revocation_record: NotRequired[
        "capo_signer.types.signing_profile_revocation_record.SigningProfileRevocationRecord"
    ]
    signing_material: NotRequired["capo_signer.types.signing_material.SigningMaterial"]
    """<p>The ARN of the certificate that the target profile uses for signing operations.</p>"""
    platform_id: NotRequired["capo_signer.types.platform_id.PlatformId"]
    """<p>The ID of the platform that is used by the target signing profile.</p>"""
    platform_display_name: NotRequired["capo_signer.types.display_name.DisplayName"]
    """<p>A human-readable name for the signing platform associated with the signing profile.</p>"""
    signature_validity_period: NotRequired[
        "capo_signer.types.signature_validity_period.SignatureValidityPeriod"
    ]
    overrides: NotRequired[
        "capo_signer.types.signing_platform_overrides.SigningPlatformOverrides"
    ]
    """<p>A list of overrides applied by the target signing profile for signing operations.</p>"""
    signing_parameters: NotRequired[
        "capo_signer.types.signing_parameters.SigningParameters"
    ]
    """<p>A map of key-value pairs for signing operations that is attached to the target signing profile.</p>"""
    status: NotRequired["capo_signer.types.signing_profile_status.SigningProfileStatus"]
    """<p>The status of the target signing profile.</p>"""
    status_reason: NotRequired["capo_signer.types.string.String"]
    """<p>Reason for the status of the target signing profile.</p>"""
    arn: NotRequired["capo_signer.types.string.String"]
    """<p>The Amazon Resource Name (ARN) for the signing profile.</p>"""
    tags: NotRequired["capo_signer.types.tag_map.TagMap"]
    """<p>A list of tags associated with the signing profile.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSigningProfileResponse:
    out: GetSigningProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("profileName") is not None:
        out["profile_name"] = data["profileName"]
    if data.get("profileVersion") is not None:
        out["profile_version"] = data["profileVersion"]
    if data.get("profileVersionArn") is not None:
        out["profile_version_arn"] = data["profileVersionArn"]
    if data.get("revocationRecord") is not None:
        import capo_signer.types.signing_profile_revocation_record

        out["revocation_record"] = (
            capo_signer.types.signing_profile_revocation_record._deserialize_json(
                data["revocationRecord"]
            )
        )
    if data.get("signingMaterial") is not None:
        import capo_signer.types.signing_material

        out["signing_material"] = capo_signer.types.signing_material._deserialize_json(
            data["signingMaterial"]
        )
    if data.get("platformId") is not None:
        out["platform_id"] = data["platformId"]
    if data.get("platformDisplayName") is not None:
        out["platform_display_name"] = data["platformDisplayName"]
    if data.get("signatureValidityPeriod") is not None:
        import capo_signer.types.signature_validity_period

        out["signature_validity_period"] = (
            capo_signer.types.signature_validity_period._deserialize_json(
                data["signatureValidityPeriod"]
            )
        )
    if data.get("overrides") is not None:
        import capo_signer.types.signing_platform_overrides

        out["overrides"] = (
            capo_signer.types.signing_platform_overrides._deserialize_json(
                data["overrides"]
            )
        )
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
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("tags") is not None:
        import capo_signer.types.tag_map

        out["tags"] = capo_signer.types.tag_map._deserialize_json(data["tags"])
    return out
