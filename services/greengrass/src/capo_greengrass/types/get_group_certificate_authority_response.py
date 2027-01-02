"""Generated from Smithy shape ``com.amazonaws.greengrass#GetGroupCertificateAuthorityResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class GetGroupCertificateAuthorityResponse(TypedDict, closed=True):
    group_certificate_authority_arn: NotRequired[
        "capo_greengrass.types.__string.__string"
    ]
    """The ARN of the certificate authority for the group."""
    group_certificate_authority_id: NotRequired[
        "capo_greengrass.types.__string.__string"
    ]
    """The ID of the certificate authority for the group."""
    pem_encoded_certificate: NotRequired["capo_greengrass.types.__string.__string"]
    """The PEM encoded certificate for the group."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetGroupCertificateAuthorityResponse:
    out: GetGroupCertificateAuthorityResponse = {}  # type: ignore[typeddict-item]
    if data.get("GroupCertificateAuthorityArn") is not None:
        out["group_certificate_authority_arn"] = data["GroupCertificateAuthorityArn"]
    if data.get("GroupCertificateAuthorityId") is not None:
        out["group_certificate_authority_id"] = data["GroupCertificateAuthorityId"]
    if data.get("PemEncodedCertificate") is not None:
        out["pem_encoded_certificate"] = data["PemEncodedCertificate"]
    return out
