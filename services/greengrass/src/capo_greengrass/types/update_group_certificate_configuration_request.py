"""Generated from Smithy shape ``com.amazonaws.greengrass#UpdateGroupCertificateConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class UpdateGroupCertificateConfigurationRequest(TypedDict, closed=True):
    certificate_expiry_in_milliseconds: NotRequired[
        "capo_greengrass.types.__string.__string"
    ]
    """The amount of time remaining before the certificate expires, in milliseconds."""
    group_id: "capo_greengrass.types.__string.__string"
    """The ID of the Greengrass group."""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateGroupCertificateConfigurationRequest) -> dict:
    out: dict = {}
    if "certificate_expiry_in_milliseconds" in value:
        out["CertificateExpiryInMilliseconds"] = value[
            "certificate_expiry_in_milliseconds"
        ]
    return out


def deserialize_json(data: dict) -> UpdateGroupCertificateConfigurationRequest:
    out: UpdateGroupCertificateConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("CertificateExpiryInMilliseconds") is not None:
        out["certificate_expiry_in_milliseconds"] = data[
            "CertificateExpiryInMilliseconds"
        ]
    if data.get("GroupId") is not None:
        out["group_id"] = data["GroupId"]
    else:
        out["group_id"] = ""
    return out
