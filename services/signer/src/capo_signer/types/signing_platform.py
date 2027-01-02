"""Generated from Smithy shape ``com.amazonaws.signer#SigningPlatform``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_signer.types.bool
    import capo_signer.types.category
    import capo_signer.types.max_size_in_mb
    import capo_signer.types.signing_configuration
    import capo_signer.types.signing_image_format
    import capo_signer.types.string


class SigningPlatform(TypedDict, closed=True):
    platform_id: NotRequired["capo_signer.types.string.String"]
    """<p>The ID of a signing platform.</p>"""
    display_name: NotRequired["capo_signer.types.string.String"]
    """<p>The display name of a signing platform.</p>"""
    partner: NotRequired["capo_signer.types.string.String"]
    """<p>Any partner entities linked to a signing platform.</p>"""
    target: NotRequired["capo_signer.types.string.String"]
    """<p>The types of targets that can be signed by a signing platform.</p>"""
    category: NotRequired["capo_signer.types.category.Category"]
    """<p>The category of a signing platform.</p>"""
    signing_configuration: NotRequired[
        "capo_signer.types.signing_configuration.SigningConfiguration"
    ]
    """<p>The configuration of a signing platform. This includes the designated hash algorithm and encryption algorithm of a signing platform.</p>"""
    signing_image_format: NotRequired[
        "capo_signer.types.signing_image_format.SigningImageFormat"
    ]
    max_size_in_mb: "capo_signer.types.max_size_in_mb.MaxSizeInMB"
    """<p>The maximum size (in MB) of code that can be signed by a signing platform.</p>"""
    revocation_supported: "capo_signer.types.bool.bool"
    """<p>Indicates whether revocation is supported for the platform.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SigningPlatform:
    out: SigningPlatform = {}  # type: ignore[typeddict-item]
    if data.get("platformId") is not None:
        out["platform_id"] = data["platformId"]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("partner") is not None:
        out["partner"] = data["partner"]
    if data.get("target") is not None:
        out["target"] = data["target"]
    if data.get("category") is not None:
        import capo_signer.types.category

        out["category"] = capo_signer.types.category._deserialize_json(data["category"])
    if data.get("signingConfiguration") is not None:
        import capo_signer.types.signing_configuration

        out["signing_configuration"] = (
            capo_signer.types.signing_configuration._deserialize_json(
                data["signingConfiguration"]
            )
        )
    if data.get("signingImageFormat") is not None:
        import capo_signer.types.signing_image_format

        out["signing_image_format"] = (
            capo_signer.types.signing_image_format._deserialize_json(
                data["signingImageFormat"]
            )
        )
    if data.get("maxSizeInMB") is not None:
        out["max_size_in_mb"] = data["maxSizeInMB"]
    else:
        out["max_size_in_mb"] = 0
    if data.get("revocationSupported") is not None:
        out["revocation_supported"] = data["revocationSupported"]
    else:
        out["revocation_supported"] = False
    return out
