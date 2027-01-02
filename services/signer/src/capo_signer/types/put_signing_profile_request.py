"""Generated from Smithy shape ``com.amazonaws.signer#PutSigningProfileRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_signer.types.platform_id
    import capo_signer.types.profile_name
    import capo_signer.types.signature_validity_period
    import capo_signer.types.signing_material
    import capo_signer.types.signing_parameters
    import capo_signer.types.signing_platform_overrides
    import capo_signer.types.tag_map


class PutSigningProfileRequest(TypedDict, closed=True):
    profile_name: "capo_signer.types.profile_name.ProfileName"
    """<p>The name of the signing profile to be created.</p>"""
    signing_material: NotRequired["capo_signer.types.signing_material.SigningMaterial"]
    """<p>The AWS Certificate Manager certificate that will be used to sign code with the new signing profile.</p>"""
    signature_validity_period: NotRequired[
        "capo_signer.types.signature_validity_period.SignatureValidityPeriod"
    ]
    """<p>The default validity period override for any signature generated using this signing profile. If unspecified, the default is 135 months.</p>"""
    platform_id: "capo_signer.types.platform_id.PlatformId"
    """<p>The ID of the signing platform to be created.</p>"""
    overrides: NotRequired[
        "capo_signer.types.signing_platform_overrides.SigningPlatformOverrides"
    ]
    """<p>A subfield of <code>platform</code>. This specifies any different configuration options that you want to apply to the chosen platform (such as a different <code>hash-algorithm</code> or <code>signing-algorithm</code>).</p>"""
    signing_parameters: NotRequired[
        "capo_signer.types.signing_parameters.SigningParameters"
    ]
    """<p>Map of key-value pairs for signing. These can include any information that you want to use during signing.</p>"""
    tags: NotRequired["capo_signer.types.tag_map.TagMap"]
    """<p>Tags to be associated with the signing profile that is being created.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutSigningProfileRequest) -> dict:
    out: dict = {}
    if "signing_material" in value:
        import capo_signer.types.signing_material

        out["signingMaterial"] = capo_signer.types.signing_material._serialize_json(
            value["signing_material"]
        )
    if "signature_validity_period" in value:
        import capo_signer.types.signature_validity_period

        out["signatureValidityPeriod"] = (
            capo_signer.types.signature_validity_period._serialize_json(
                value["signature_validity_period"]
            )
        )
    out["platformId"] = value["platform_id"]
    if "overrides" in value:
        import capo_signer.types.signing_platform_overrides

        out["overrides"] = capo_signer.types.signing_platform_overrides._serialize_json(
            value["overrides"]
        )
    if "signing_parameters" in value:
        import capo_signer.types.signing_parameters

        out["signingParameters"] = capo_signer.types.signing_parameters._serialize_json(
            value["signing_parameters"]
        )
    if "tags" in value:
        import capo_signer.types.tag_map

        out["tags"] = capo_signer.types.tag_map._serialize_json(value["tags"])
    return out
