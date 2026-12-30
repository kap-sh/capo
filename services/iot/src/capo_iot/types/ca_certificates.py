"""Generated from Smithy shape ``com.amazonaws.iot#CACertificates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.ca_certificate

CACertificates: TypeAlias = list["capo_iot.types.ca_certificate.CACertificate"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> CACertificates:
    import capo_iot.types.ca_certificate

    out: CACertificates = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.ca_certificate.deserialize_json(item))
    return out
