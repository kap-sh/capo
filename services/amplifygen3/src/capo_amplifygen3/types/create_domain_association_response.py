"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CreateDomainAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.dns_record_list
    import capo_amplifygen3.types.domain_association_arn
    import capo_amplifygen3.types.domain_association_status


class CreateDomainAssociationResponse(TypedDict, closed=True):
    domain_association_arn: (
        "capo_amplifygen3.types.domain_association_arn.DomainAssociationArn"
    )
    """<p>The Amazon Resource Name (ARN) of the domain association.</p>"""
    domain_status: (
        "capo_amplifygen3.types.domain_association_status.DomainAssociationStatus"
    )
    """<p>The status of the domain association.</p>"""
    dns_records: "capo_amplifygen3.types.dns_record_list.DnsRecordList"
    """<p>The DNS records that must be configured for the domain.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateDomainAssociationResponse) -> dict:
    out: dict = {}
    out["DomainAssociationArn"] = value["domain_association_arn"]
    import capo_amplifygen3.types.domain_association_status

    out["DomainStatus"] = (
        capo_amplifygen3.types.domain_association_status.serialize_json(
            value["domain_status"]
        )
    )
    import capo_amplifygen3.types.dns_record_list

    out["DnsRecords"] = capo_amplifygen3.types.dns_record_list.serialize_json(
        value["dns_records"]
    )
    return out


def deserialize_json(data: dict) -> CreateDomainAssociationResponse:
    out: CreateDomainAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainAssociationArn") is not None:
        out["domain_association_arn"] = data["DomainAssociationArn"]
    else:
        out["domain_association_arn"] = ""
    if data.get("DomainStatus") is not None:
        import capo_amplifygen3.types.domain_association_status

        out["domain_status"] = (
            capo_amplifygen3.types.domain_association_status.deserialize_json(
                data["DomainStatus"]
            )
        )
    else:
        import typing

        out["domain_status"] = typing.cast(
            "capo_amplifygen3.types.domain_association_status.DomainAssociationStatus",
            "",
        )
    if data.get("DnsRecords") is not None:
        import capo_amplifygen3.types.dns_record_list

        out["dns_records"] = capo_amplifygen3.types.dns_record_list.deserialize_json(
            data["DnsRecords"]
        )
    else:
        out["dns_records"] = []
    return out
