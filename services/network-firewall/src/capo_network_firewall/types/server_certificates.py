"""Generated from Smithy shape ``com.amazonaws.networkfirewall#ServerCertificates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.server_certificate

ServerCertificates: TypeAlias = list[
    "capo_network_firewall.types.server_certificate.ServerCertificate"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ServerCertificates) -> list:
    import capo_network_firewall.types.server_certificate

    out: list = []
    for item in value:
        out.append(
            capo_network_firewall.types.server_certificate._serialize_aws_json_1_0(item)
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> ServerCertificates:
    import capo_network_firewall.types.server_certificate

    out: ServerCertificates = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.server_certificate._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ServerCertificates) -> list:
    import capo_network_firewall.types.server_certificate

    out: list = []
    for item in value:
        out.append(capo_network_firewall.types.server_certificate._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> ServerCertificates:
    import capo_network_firewall.types.server_certificate

    out: ServerCertificates = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.server_certificate._deserialize_cbor(item)
        )
    return out
