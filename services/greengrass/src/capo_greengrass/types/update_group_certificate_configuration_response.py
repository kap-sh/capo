"""Generated from Smithy shape ``com.amazonaws.greengrass#UpdateGroupCertificateConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class UpdateGroupCertificateConfigurationResponse(TypedDict, closed=True):
    certificate_authority_expiry_in_milliseconds: NotRequired[
        "capo_greengrass.types.__string.__string"
    ]
    """The amount of time remaining before the certificate authority expires, in milliseconds."""
    certificate_expiry_in_milliseconds: NotRequired[
        "capo_greengrass.types.__string.__string"
    ]
    """The amount of time remaining before the certificate expires, in milliseconds."""
    group_id: NotRequired["capo_greengrass.types.__string.__string"]
    """The ID of the group certificate configuration."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateGroupCertificateConfigurationResponse:
    out: UpdateGroupCertificateConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("CertificateAuthorityExpiryInMilliseconds") is not None:
        out["certificate_authority_expiry_in_milliseconds"] = data[
            "CertificateAuthorityExpiryInMilliseconds"
        ]
    if data.get("CertificateExpiryInMilliseconds") is not None:
        out["certificate_expiry_in_milliseconds"] = data[
            "CertificateExpiryInMilliseconds"
        ]
    if data.get("GroupId") is not None:
        out["group_id"] = data["GroupId"]
    return out
