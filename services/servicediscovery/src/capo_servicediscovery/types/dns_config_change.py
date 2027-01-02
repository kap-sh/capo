"""Generated from Smithy shape ``com.amazonaws.servicediscovery#DnsConfigChange``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_servicediscovery.types.dns_record_list


class DnsConfigChange(TypedDict, closed=True):
    dns_records: "capo_servicediscovery.types.dns_record_list.DnsRecordList"
    """<p>An array that contains one <code>DnsRecord</code> object for each Route 53 record that you want Cloud Map to create when you register an instance.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DnsConfigChange) -> dict:
    out: dict = {}
    import capo_servicediscovery.types.dns_record_list

    out["DnsRecords"] = (
        capo_servicediscovery.types.dns_record_list._serialize_aws_json_1_1(
            value["dns_records"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DnsConfigChange) -> dict:
    out: dict = {}
    import capo_servicediscovery.types.dns_record_list

    out["DnsRecords"] = capo_servicediscovery.types.dns_record_list._serialize_cbor(
        value["dns_records"]
    )
    return out
