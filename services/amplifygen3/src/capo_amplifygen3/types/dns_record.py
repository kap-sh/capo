"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DnsRecord``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.dns_record_purpose
    import capo_amplifygen3.types.dns_record_type


class DnsRecord(TypedDict, closed=True):
    type: "capo_amplifygen3.types.dns_record_type.DnsRecordType"
    """<p>The type of the DNS record.</p>"""
    name: "str"
    """<p>The name of the DNS record.</p>"""
    value: "str"
    """<p>The value of the DNS record.</p>"""
    purpose: "capo_amplifygen3.types.dns_record_purpose.DnsRecordPurpose"
    """<p>The purpose of the DNS record.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DnsRecord) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.dns_record_type

    out["Type"] = capo_amplifygen3.types.dns_record_type.serialize_json(value["type"])
    out["Name"] = value["name"]
    out["Value"] = value["value"]
    import capo_amplifygen3.types.dns_record_purpose

    out["Purpose"] = capo_amplifygen3.types.dns_record_purpose.serialize_json(
        value["purpose"]
    )
    return out


def deserialize_json(data: dict) -> DnsRecord:
    out: DnsRecord = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_amplifygen3.types.dns_record_type

        out["type"] = capo_amplifygen3.types.dns_record_type.deserialize_json(
            data["Type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_amplifygen3.types.dns_record_type.DnsRecordType", ""
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    else:
        out["value"] = ""
    if data.get("Purpose") is not None:
        import capo_amplifygen3.types.dns_record_purpose

        out["purpose"] = capo_amplifygen3.types.dns_record_purpose.deserialize_json(
            data["Purpose"]
        )
    else:
        import typing

        out["purpose"] = typing.cast(
            "capo_amplifygen3.types.dns_record_purpose.DnsRecordPurpose", ""
        )
    return out
