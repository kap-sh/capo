"""Generated from Smithy shape ``com.amazonaws.greengrass#GetGroupCertificateAuthorityRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class GetGroupCertificateAuthorityRequest(TypedDict, closed=True):
    certificate_authority_id: "capo_greengrass.types.__string.__string"
    """The ID of the certificate authority."""
    group_id: "capo_greengrass.types.__string.__string"
    """The ID of the Greengrass group."""


# --- restJson1 ser/de ---
def serialize_json(value: GetGroupCertificateAuthorityRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetGroupCertificateAuthorityRequest:
    out: GetGroupCertificateAuthorityRequest = {}  # type: ignore[typeddict-item]
    if data.get("CertificateAuthorityId") is not None:
        out["certificate_authority_id"] = data["CertificateAuthorityId"]
    else:
        out["certificate_authority_id"] = ""
    if data.get("GroupId") is not None:
        out["group_id"] = data["GroupId"]
    else:
        out["group_id"] = ""
    return out
