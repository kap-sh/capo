"""Generated from Smithy shape ``com.amazonaws.iotwireless#DakCertificateMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.dak_certificate_metadata

DakCertificateMetadataList: TypeAlias = list[
    "capo_iot_wireless.types.dak_certificate_metadata.DakCertificateMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DakCertificateMetadataList:
    import capo_iot_wireless.types.dak_certificate_metadata

    out: DakCertificateMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_wireless.types.dak_certificate_metadata._deserialize_json(item)
        )
    return out
