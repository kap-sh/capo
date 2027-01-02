"""Generated from Smithy shape ``com.amazonaws.servicediscovery#PublicDnsPropertiesMutableChange``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_servicediscovery.types.soa_change


class PublicDnsPropertiesMutableChange(TypedDict, closed=True):
    soa: "capo_servicediscovery.types.soa_change.SOAChange"
    """<p>Updated fields for the Start of Authority (SOA) record for the hosted zone for the public DNS namespace.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PublicDnsPropertiesMutableChange) -> dict:
    out: dict = {}
    import capo_servicediscovery.types.soa_change

    out["SOA"] = capo_servicediscovery.types.soa_change._serialize_aws_json_1_1(
        value["soa"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PublicDnsPropertiesMutableChange) -> dict:
    out: dict = {}
    import capo_servicediscovery.types.soa_change

    out["SOA"] = capo_servicediscovery.types.soa_change._serialize_cbor(value["soa"])
    return out
