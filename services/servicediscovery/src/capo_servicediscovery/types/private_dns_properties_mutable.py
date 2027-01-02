"""Generated from Smithy shape ``com.amazonaws.servicediscovery#PrivateDnsPropertiesMutable``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_servicediscovery.types.soa


class PrivateDnsPropertiesMutable(TypedDict, closed=True):
    soa: "capo_servicediscovery.types.soa.SOA"
    """<p>Fields for the Start of Authority (SOA) record for the hosted zone for the private DNS namespace.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PrivateDnsPropertiesMutable) -> dict:
    out: dict = {}
    import capo_servicediscovery.types.soa

    out["SOA"] = capo_servicediscovery.types.soa._serialize_aws_json_1_1(value["soa"])
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PrivateDnsPropertiesMutable) -> dict:
    out: dict = {}
    import capo_servicediscovery.types.soa

    out["SOA"] = capo_servicediscovery.types.soa._serialize_cbor(value["soa"])
    return out
