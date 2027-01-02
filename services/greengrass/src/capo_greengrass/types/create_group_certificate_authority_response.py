"""Generated from Smithy shape ``com.amazonaws.greengrass#CreateGroupCertificateAuthorityResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class CreateGroupCertificateAuthorityResponse(TypedDict, closed=True):
    group_certificate_authority_arn: NotRequired[
        "capo_greengrass.types.__string.__string"
    ]
    """The ARN of the group certificate authority."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateGroupCertificateAuthorityResponse:
    out: CreateGroupCertificateAuthorityResponse = {}  # type: ignore[typeddict-item]
    if data.get("GroupCertificateAuthorityArn") is not None:
        out["group_certificate_authority_arn"] = data["GroupCertificateAuthorityArn"]
    return out
