"""Generated from Smithy shape ``com.amazonaws.kafka#GetBootstrapBrokersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string


class GetBootstrapBrokersResponse(TypedDict, closed=True):
    bootstrap_broker_string: NotRequired["capo_kafka.types.__string.__string"]
    """<p>A string containing one or more hostname:port pairs.</p>"""
    bootstrap_broker_string_tls: NotRequired["capo_kafka.types.__string.__string"]
    """<p>A string containing one or more DNS names (or IP) and TLS port pairs.</p>"""
    bootstrap_broker_string_sasl_scram: NotRequired[
        "capo_kafka.types.__string.__string"
    ]
    """<p>A string containing one or more DNS names (or IP) and Sasl Scram port pairs.</p>"""
    bootstrap_broker_string_sasl_iam: NotRequired["capo_kafka.types.__string.__string"]
    """<p>A string that contains one or more DNS names (or IP addresses) and SASL IAM port pairs.</p>"""
    bootstrap_broker_string_public_tls: NotRequired[
        "capo_kafka.types.__string.__string"
    ]
    """<p>A string containing one or more DNS names (or IP) and TLS port pairs.</p>"""
    bootstrap_broker_string_public_sasl_scram: NotRequired[
        "capo_kafka.types.__string.__string"
    ]
    """<p>A string containing one or more DNS names (or IP) and Sasl Scram port pairs.</p>"""
    bootstrap_broker_string_public_sasl_iam: NotRequired[
        "capo_kafka.types.__string.__string"
    ]
    """<p>A string that contains one or more DNS names (or IP addresses) and SASL IAM port pairs.</p>"""
    bootstrap_broker_string_vpc_connectivity_tls: NotRequired[
        "capo_kafka.types.__string.__string"
    ]
    """<p>A string containing one or more DNS names (or IP) and TLS port pairs for VPC connectivity.</p>"""
    bootstrap_broker_string_vpc_connectivity_sasl_scram: NotRequired[
        "capo_kafka.types.__string.__string"
    ]
    """<p>A string containing one or more DNS names (or IP) and SASL/SCRAM port pairs for VPC connectivity.</p>"""
    bootstrap_broker_string_vpc_connectivity_sasl_iam: NotRequired[
        "capo_kafka.types.__string.__string"
    ]
    """<p>A string containing one or more DNS names (or IP) and SASL/IAM port pairs for VPC connectivity.</p>"""
    bootstrap_broker_string_ipv6: NotRequired["capo_kafka.types.__string.__string"]
    """<p>A string that contains one or more DNS names (or IP) and port pairs for IPv6 connectivity.</p>"""
    bootstrap_broker_string_tls_ipv6: NotRequired["capo_kafka.types.__string.__string"]
    """<p>A string that contains one or more DNS names (or IP) and TLS port pairs for IPv6 connectivity.</p>"""
    bootstrap_broker_string_sasl_scram_ipv6: NotRequired[
        "capo_kafka.types.__string.__string"
    ]
    """<p>A string that contains one or more DNS names (or IP) and SASL SCRAM port pairs for IPv6 connectivity.</p>"""
    bootstrap_broker_string_sasl_iam_ipv6: NotRequired[
        "capo_kafka.types.__string.__string"
    ]
    """<p>A string that contains one or more DNS names (or IP) and SASL IAM port pairs for IPv6 connectivity.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetBootstrapBrokersResponse:
    out: GetBootstrapBrokersResponse = {}  # type: ignore[typeddict-item]
    if data.get("bootstrapBrokerString") is not None:
        out["bootstrap_broker_string"] = data["bootstrapBrokerString"]
    if data.get("bootstrapBrokerStringTls") is not None:
        out["bootstrap_broker_string_tls"] = data["bootstrapBrokerStringTls"]
    if data.get("bootstrapBrokerStringSaslScram") is not None:
        out["bootstrap_broker_string_sasl_scram"] = data[
            "bootstrapBrokerStringSaslScram"
        ]
    if data.get("bootstrapBrokerStringSaslIam") is not None:
        out["bootstrap_broker_string_sasl_iam"] = data["bootstrapBrokerStringSaslIam"]
    if data.get("bootstrapBrokerStringPublicTls") is not None:
        out["bootstrap_broker_string_public_tls"] = data[
            "bootstrapBrokerStringPublicTls"
        ]
    if data.get("bootstrapBrokerStringPublicSaslScram") is not None:
        out["bootstrap_broker_string_public_sasl_scram"] = data[
            "bootstrapBrokerStringPublicSaslScram"
        ]
    if data.get("bootstrapBrokerStringPublicSaslIam") is not None:
        out["bootstrap_broker_string_public_sasl_iam"] = data[
            "bootstrapBrokerStringPublicSaslIam"
        ]
    if data.get("bootstrapBrokerStringVpcConnectivityTls") is not None:
        out["bootstrap_broker_string_vpc_connectivity_tls"] = data[
            "bootstrapBrokerStringVpcConnectivityTls"
        ]
    if data.get("bootstrapBrokerStringVpcConnectivitySaslScram") is not None:
        out["bootstrap_broker_string_vpc_connectivity_sasl_scram"] = data[
            "bootstrapBrokerStringVpcConnectivitySaslScram"
        ]
    if data.get("bootstrapBrokerStringVpcConnectivitySaslIam") is not None:
        out["bootstrap_broker_string_vpc_connectivity_sasl_iam"] = data[
            "bootstrapBrokerStringVpcConnectivitySaslIam"
        ]
    if data.get("bootstrapBrokerStringIpv6") is not None:
        out["bootstrap_broker_string_ipv6"] = data["bootstrapBrokerStringIpv6"]
    if data.get("bootstrapBrokerStringTlsIpv6") is not None:
        out["bootstrap_broker_string_tls_ipv6"] = data["bootstrapBrokerStringTlsIpv6"]
    if data.get("bootstrapBrokerStringSaslScramIpv6") is not None:
        out["bootstrap_broker_string_sasl_scram_ipv6"] = data[
            "bootstrapBrokerStringSaslScramIpv6"
        ]
    if data.get("bootstrapBrokerStringSaslIamIpv6") is not None:
        out["bootstrap_broker_string_sasl_iam_ipv6"] = data[
            "bootstrapBrokerStringSaslIamIpv6"
        ]
    return out
