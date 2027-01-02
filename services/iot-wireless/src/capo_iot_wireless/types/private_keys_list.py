"""Generated from Smithy shape ``com.amazonaws.iotwireless#PrivateKeysList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.certificate_list

PrivateKeysList: TypeAlias = list[
    "capo_iot_wireless.types.certificate_list.CertificateList"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PrivateKeysList:
    import capo_iot_wireless.types.certificate_list

    out: PrivateKeysList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot_wireless.types.certificate_list._deserialize_json(item))
    return out
