"""Generated from Smithy shape ``com.amazonaws.servicediscovery#PublicDnsNamespaceProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_servicediscovery.types.public_dns_properties_mutable


class PublicDnsNamespaceProperties(TypedDict, closed=True):
    dns_properties: "capo_servicediscovery.types.public_dns_properties_mutable.PublicDnsPropertiesMutable"
    """<p>DNS properties for the public DNS namespace.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PublicDnsNamespaceProperties) -> dict:
    out: dict = {}
    import capo_servicediscovery.types.public_dns_properties_mutable

    out["DnsProperties"] = (
        capo_servicediscovery.types.public_dns_properties_mutable._serialize_aws_json_1_1(
            value["dns_properties"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PublicDnsNamespaceProperties) -> dict:
    out: dict = {}
    import capo_servicediscovery.types.public_dns_properties_mutable

    out["DnsProperties"] = (
        capo_servicediscovery.types.public_dns_properties_mutable._serialize_cbor(
            value["dns_properties"]
        )
    )
    return out
