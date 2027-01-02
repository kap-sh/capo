"""Generated from Smithy shape ``com.amazonaws.servicediscovery#PrivateDnsNamespaceProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_servicediscovery.types.private_dns_properties_mutable


class PrivateDnsNamespaceProperties(TypedDict, closed=True):
    dns_properties: "capo_servicediscovery.types.private_dns_properties_mutable.PrivateDnsPropertiesMutable"
    """<p>DNS properties for the private DNS namespace.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PrivateDnsNamespaceProperties) -> dict:
    out: dict = {}
    import capo_servicediscovery.types.private_dns_properties_mutable

    out["DnsProperties"] = (
        capo_servicediscovery.types.private_dns_properties_mutable._serialize_aws_json_1_1(
            value["dns_properties"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PrivateDnsNamespaceProperties) -> dict:
    out: dict = {}
    import capo_servicediscovery.types.private_dns_properties_mutable

    out["DnsProperties"] = (
        capo_servicediscovery.types.private_dns_properties_mutable._serialize_cbor(
            value["dns_properties"]
        )
    )
    return out
