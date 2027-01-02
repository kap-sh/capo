"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#CreateListenerInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.actions
    import capo_elastic_load_balancing_v2.types.alpn_policy_name
    import capo_elastic_load_balancing_v2.types.certificate_list
    import capo_elastic_load_balancing_v2.types.load_balancer_arn
    import capo_elastic_load_balancing_v2.types.mutual_authentication_attributes
    import capo_elastic_load_balancing_v2.types.port
    import capo_elastic_load_balancing_v2.types.protocol_enum
    import capo_elastic_load_balancing_v2.types.ssl_policy_name
    import capo_elastic_load_balancing_v2.types.tag_list


class CreateListenerInput(TypedDict, closed=True):
    load_balancer_arn: NotRequired[
        "capo_elastic_load_balancing_v2.types.load_balancer_arn.LoadBalancerArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the load balancer.</p>"""
    protocol: NotRequired[
        "capo_elastic_load_balancing_v2.types.protocol_enum.ProtocolEnum"
    ]
    """<p>The protocol for connections from clients to the load balancer. For Application Load Balancers, the supported protocols are HTTP and HTTPS. For Network Load Balancers, the supported protocols are TCP, TLS, UDP, TCP_UDP, QUIC, and TCP_QUIC. You can’t specify the UDP, TCP_UDP, QUIC, or TCP_QUIC protocol if dual-stack mode is enabled. You can't specify a protocol for a Gateway Load Balancer.</p>"""
    port: NotRequired["capo_elastic_load_balancing_v2.types.port.Port"]
    """<p>The port on which the load balancer is listening. You can't specify a port for a Gateway Load Balancer.</p>"""
    ssl_policy: NotRequired[
        "capo_elastic_load_balancing_v2.types.ssl_policy_name.SslPolicyName"
    ]
    """<p>[HTTPS and TLS listeners] The security policy that defines which protocols and ciphers are supported.</p> <p>We recommend <code>ELBSecurityPolicy-TLS13-1-2-Res-PQ-2025-09</code>, which supports TLS 1.3 and TLS 1.2 and offers hybrid post-quantum key exchange. For more information about post-quantum cryptography, see <a href="http://aws.amazon.com/security/post-quantum-cryptography/migrating-to-post-quantum-cryptography/">Migrating to quantum-resistant cryptography</a> on the Amazon Web Services website.</p> <ul> <li> <p>If you need a FIPS security policy, we recommend <code>ELBSecurityPolicy-TLS13-1-2-Res-FIPS-PQ-2025-09</code>.</p> </li> <li> <p>[Application Load Balancers] If you need a CNSA 2.0 security policy, we recommend <code>ELBSecurityPolicy-TLS13-1-2-CNSA2-INTEROP2-FIPS-PQ-2026-07</code>.</p> </li> </ul> <p>For more information, see <a href="https://docs.aws.amazon.com/elasticloadbalancing/latest/application/describe-ssl-policies.html">Security policies</a> in the <i>Application Load Balancers Guide</i> and <a href="https://docs.aws.amazon.com/elasticloadbalancing/latest/network/describe-ssl-policies.html">Security policies</a> in the <i>Network Load Balancers Guide</i>.</p>"""
    certificates: NotRequired[
        "capo_elastic_load_balancing_v2.types.certificate_list.CertificateList"
    ]
    """<p>[HTTPS and TLS listeners] The default certificate for the listener. You must provide exactly one certificate. Set <code>CertificateArn</code> to the certificate ARN but do not set <code>IsDefault</code>.</p>"""
    default_actions: NotRequired["capo_elastic_load_balancing_v2.types.actions.Actions"]
    """<p>The actions for the default rule.</p>"""
    alpn_policy: NotRequired[
        "capo_elastic_load_balancing_v2.types.alpn_policy_name.AlpnPolicyName"
    ]
    """<p>[TLS listeners] The name of the Application-Layer Protocol Negotiation (ALPN) policy. You can specify one policy name. The following are the possible values:</p> <ul> <li> <p> <code>HTTP1Only</code> </p> </li> <li> <p> <code>HTTP2Only</code> </p> </li> <li> <p> <code>HTTP2Optional</code> </p> </li> <li> <p> <code>HTTP2Preferred</code> </p> </li> <li> <p> <code>None</code> </p> </li> </ul> <p>For more information, see <a href="https://docs.aws.amazon.com/elasticloadbalancing/latest/network/load-balancer-listeners.html#alpn-policies">ALPN policies</a> in the <i>Network Load Balancers Guide</i>.</p>"""
    tags: NotRequired["capo_elastic_load_balancing_v2.types.tag_list.TagList"]
    """<p>The tags to assign to the listener.</p>"""
    mutual_authentication: NotRequired[
        "capo_elastic_load_balancing_v2.types.mutual_authentication_attributes.MutualAuthenticationAttributes"
    ]
    """<p>[HTTPS and TLS listeners] The mutual authentication configuration information.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateListenerInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "load_balancer_arn" in value:
        pairs.append((f"{key_prefix}LoadBalancerArn", str(value["load_balancer_arn"])))
    if "protocol" in value:
        import capo_elastic_load_balancing_v2.types.protocol_enum

        capo_elastic_load_balancing_v2.types.protocol_enum._serialize_query(
            value["protocol"], pairs, f"{key_prefix}Protocol"
        )
    if "port" in value:
        pairs.append((f"{key_prefix}Port", str(value["port"])))
    if "ssl_policy" in value:
        pairs.append((f"{key_prefix}SslPolicy", str(value["ssl_policy"])))
    if "certificates" in value:
        import capo_elastic_load_balancing_v2.types.certificate_list

        capo_elastic_load_balancing_v2.types.certificate_list._serialize_query(
            value["certificates"], pairs, f"{key_prefix}Certificates"
        )
    if "default_actions" in value:
        import capo_elastic_load_balancing_v2.types.actions

        capo_elastic_load_balancing_v2.types.actions._serialize_query(
            value["default_actions"], pairs, f"{key_prefix}DefaultActions"
        )
    if "alpn_policy" in value:
        import capo_elastic_load_balancing_v2.types.alpn_policy_name

        capo_elastic_load_balancing_v2.types.alpn_policy_name._serialize_query(
            value["alpn_policy"], pairs, f"{key_prefix}AlpnPolicy"
        )
    if "tags" in value:
        import capo_elastic_load_balancing_v2.types.tag_list

        capo_elastic_load_balancing_v2.types.tag_list._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
    if "mutual_authentication" in value:
        import capo_elastic_load_balancing_v2.types.mutual_authentication_attributes

        capo_elastic_load_balancing_v2.types.mutual_authentication_attributes._serialize_query(
            value["mutual_authentication"], pairs, f"{key_prefix}MutualAuthentication"
        )
