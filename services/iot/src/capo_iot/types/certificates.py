"""Generated from Smithy shape ``com.amazonaws.iot#Certificates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.certificate

Certificates: TypeAlias = list["capo_iot.types.certificate.Certificate"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Certificates:
    import capo_iot.types.certificate

    out: Certificates = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.certificate._deserialize_json(item))
    return out
