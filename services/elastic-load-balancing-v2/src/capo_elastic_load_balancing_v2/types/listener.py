"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#Listener``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.actions
    import capo_elastic_load_balancing_v2.types.alpn_policy_name
    import capo_elastic_load_balancing_v2.types.certificate_list
    import capo_elastic_load_balancing_v2.types.listener_arn
    import capo_elastic_load_balancing_v2.types.load_balancer_arn
    import capo_elastic_load_balancing_v2.types.mutual_authentication_attributes
    import capo_elastic_load_balancing_v2.types.port
    import capo_elastic_load_balancing_v2.types.protocol_enum
    import capo_elastic_load_balancing_v2.types.ssl_policy_name


class Listener(TypedDict, closed=True):
    listener_arn: NotRequired[
        "capo_elastic_load_balancing_v2.types.listener_arn.ListenerArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the listener.</p>"""
    load_balancer_arn: NotRequired[
        "capo_elastic_load_balancing_v2.types.load_balancer_arn.LoadBalancerArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the load balancer.</p>"""
    port: NotRequired["capo_elastic_load_balancing_v2.types.port.Port"]
    """<p>The port on which the load balancer is listening.</p>"""
    protocol: NotRequired[
        "capo_elastic_load_balancing_v2.types.protocol_enum.ProtocolEnum"
    ]
    """<p>The protocol for connections from clients to the load balancer.</p>"""
    certificates: NotRequired[
        "capo_elastic_load_balancing_v2.types.certificate_list.CertificateList"
    ]
    """<p>[HTTPS or TLS listener] The default certificate for the listener.</p>"""
    ssl_policy: NotRequired[
        "capo_elastic_load_balancing_v2.types.ssl_policy_name.SslPolicyName"
    ]
    """<p>[HTTPS or TLS listener] The security policy that defines which protocols and ciphers are supported.</p>"""
    default_actions: NotRequired["capo_elastic_load_balancing_v2.types.actions.Actions"]
    """<p>The default actions for the listener.</p>"""
    alpn_policy: NotRequired[
        "capo_elastic_load_balancing_v2.types.alpn_policy_name.AlpnPolicyName"
    ]
    """<p>[TLS listener] The name of the Application-Layer Protocol Negotiation (ALPN) policy.</p>"""
    mutual_authentication: NotRequired[
        "capo_elastic_load_balancing_v2.types.mutual_authentication_attributes.MutualAuthenticationAttributes"
    ]
    """<p>The mutual authentication configuration information.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> Listener:
    out: Listener = {}  # type: ignore[typeddict-item]
    child_listener_arn = el.find("ListenerArn")
    if child_listener_arn is not None:
        out["listener_arn"] = str(child_listener_arn.text or "")
    child_load_balancer_arn = el.find("LoadBalancerArn")
    if child_load_balancer_arn is not None:
        out["load_balancer_arn"] = str(child_load_balancer_arn.text or "")
    child_port = el.find("Port")
    if child_port is not None:
        out["port"] = int(child_port.text or "")
    child_protocol = el.find("Protocol")
    if child_protocol is not None:
        import capo_elastic_load_balancing_v2.types.protocol_enum

        out["protocol"] = (
            capo_elastic_load_balancing_v2.types.protocol_enum._deserialize_query(
                child_protocol
            )
        )
    child_certificates = el.find("Certificates")
    if child_certificates is not None:
        import capo_elastic_load_balancing_v2.types.certificate_list

        out["certificates"] = (
            capo_elastic_load_balancing_v2.types.certificate_list._deserialize_query(
                child_certificates
            )
        )
    child_ssl_policy = el.find("SslPolicy")
    if child_ssl_policy is not None:
        out["ssl_policy"] = str(child_ssl_policy.text or "")
    child_default_actions = el.find("DefaultActions")
    if child_default_actions is not None:
        import capo_elastic_load_balancing_v2.types.actions

        out["default_actions"] = (
            capo_elastic_load_balancing_v2.types.actions._deserialize_query(
                child_default_actions
            )
        )
    child_alpn_policy = el.find("AlpnPolicy")
    if child_alpn_policy is not None:
        import capo_elastic_load_balancing_v2.types.alpn_policy_name

        out["alpn_policy"] = (
            capo_elastic_load_balancing_v2.types.alpn_policy_name._deserialize_query(
                child_alpn_policy
            )
        )
    child_mutual_authentication = el.find("MutualAuthentication")
    if child_mutual_authentication is not None:
        import capo_elastic_load_balancing_v2.types.mutual_authentication_attributes

        out["mutual_authentication"] = (
            capo_elastic_load_balancing_v2.types.mutual_authentication_attributes._deserialize_query(
                child_mutual_authentication
            )
        )
    return out
