"""Generated from Smithy shape ``com.amazonaws.iot#OutgoingCertificates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.outgoing_certificate

OutgoingCertificates: TypeAlias = list[
    "capo_iot.types.outgoing_certificate.OutgoingCertificate"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OutgoingCertificates:
    import capo_iot.types.outgoing_certificate

    out: OutgoingCertificates = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.outgoing_certificate._deserialize_json(item))
    return out
