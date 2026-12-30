"""Generated from Smithy shape ``com.amazonaws.cloudfront#ManagedCertificateStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element

ManagedCertificateStatus: TypeAlias = Literal[
    "pending-validation",
    "issued",
    "inactive",
    "expired",
    "validation-timed-out",
    "revoked",
    "failed",
]


# --- restXml ser/de ---
def from_xml_text(text: str) -> ManagedCertificateStatus:
    return cast(ManagedCertificateStatus, text)


def deserialize_xml(el: Element) -> ManagedCertificateStatus:
    return from_xml_text(el.text or "")
