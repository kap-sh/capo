"""Generated from Smithy shape ``com.amazonaws.servicediscovery#PublicDnsNamespacePropertiesChange``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_servicediscovery.types.public_dns_properties_mutable_change


class PublicDnsNamespacePropertiesChange(TypedDict, closed=True):
    dns_properties: "capo_servicediscovery.types.public_dns_properties_mutable_change.PublicDnsPropertiesMutableChange"
    """<p>Updated DNS properties for the hosted zone for the public DNS namespace.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PublicDnsNamespacePropertiesChange) -> dict:
    out: dict = {}
    import capo_servicediscovery.types.public_dns_properties_mutable_change

    out["DnsProperties"] = (
        capo_servicediscovery.types.public_dns_properties_mutable_change._serialize_aws_json_1_1(
            value["dns_properties"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PublicDnsNamespacePropertiesChange) -> dict:
    out: dict = {}
    import capo_servicediscovery.types.public_dns_properties_mutable_change

    out["DnsProperties"] = (
        capo_servicediscovery.types.public_dns_properties_mutable_change._serialize_cbor(
            value["dns_properties"]
        )
    )
    return out
