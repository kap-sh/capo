"""Generated from Smithy shape ``com.amazonaws.networkfirewall#Certificates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.tls_certificate_data

Certificates: TypeAlias = list[
    "capo_network_firewall.types.tls_certificate_data.TlsCertificateData"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> Certificates:
    import capo_network_firewall.types.tls_certificate_data

    out: Certificates = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.tls_certificate_data._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Certificates:
    import capo_network_firewall.types.tls_certificate_data

    out: Certificates = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.tls_certificate_data._deserialize_cbor(item)
        )
    return out
