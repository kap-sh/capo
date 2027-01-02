"""Generated from Smithy shape ``com.amazonaws.greengrass#__listOfGroupCertificateAuthorityProperties``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrass.types.group_certificate_authority_properties

__listOfGroupCertificateAuthorityProperties: TypeAlias = list[
    "capo_greengrass.types.group_certificate_authority_properties.GroupCertificateAuthorityProperties"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfGroupCertificateAuthorityProperties:
    import capo_greengrass.types.group_certificate_authority_properties

    out: __listOfGroupCertificateAuthorityProperties = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_greengrass.types.group_certificate_authority_properties._deserialize_json(
                item
            )
        )
    return out
