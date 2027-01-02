"""Generated from Smithy shape ``com.amazonaws.iot#ServerCertificates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.server_certificate_summary

ServerCertificates: TypeAlias = list[
    "capo_iot.types.server_certificate_summary.ServerCertificateSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServerCertificates:
    import capo_iot.types.server_certificate_summary

    out: ServerCertificates = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.server_certificate_summary._deserialize_json(item))
    return out
