"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetDomainAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.certificate_status
    import capo_amplifygen3.types.custom_domain_name
    import capo_amplifygen3.types.dns_management_type
    import capo_amplifygen3.types.dns_record_list
    import capo_amplifygen3.types.domain_association_arn
    import capo_amplifygen3.types.domain_association_status
    import capo_amplifygen3.types.domain_status_reason_code
    import capo_amplifygen3.types.ownership_verification_status
    import capo_amplifygen3.types.routing


class GetDomainAssociationResponse(TypedDict, closed=True):
    domain_association_arn: (
        "capo_amplifygen3.types.domain_association_arn.DomainAssociationArn"
    )
    """<p>The Amazon Resource Name (ARN) of the domain association.</p>"""
    domain_name: "capo_amplifygen3.types.custom_domain_name.CustomDomainName"
    """<p>The fully qualified domain name.</p>"""
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    routing: "capo_amplifygen3.types.routing.Routing"
    """<p>The routing configuration for the domain.</p>"""
    dns_management_type: "capo_amplifygen3.types.dns_management_type.DnsManagementType"
    """<p>How DNS records for the domain are managed.</p>"""
    domain_status: (
        "capo_amplifygen3.types.domain_association_status.DomainAssociationStatus"
    )
    """<p>The status of the domain association.</p>"""
    status_reason_code: NotRequired[
        "capo_amplifygen3.types.domain_status_reason_code.DomainStatusReasonCode"
    ]
    """<p>A code that identifies the reason for the status.</p>"""
    status_message: NotRequired["str"]
    """<p>A message describing the status.</p>"""
    ownership_verification_status: NotRequired[
        "capo_amplifygen3.types.ownership_verification_status.OwnershipVerificationStatus"
    ]
    """<p>The status of domain ownership verification.</p>"""
    certificate_status: NotRequired[
        "capo_amplifygen3.types.certificate_status.CertificateStatus"
    ]
    """<p>The status of the domain's TLS certificate.</p>"""
    dns_records: "capo_amplifygen3.types.dns_record_list.DnsRecordList"
    """<p>The DNS records that must be configured for the domain.</p>"""
    created_at: "datetime.datetime"
    """<p>The time at which the domain association was created. The value is in ISO-8601 format.</p>"""
    updated_at: "datetime.datetime"
    """<p>The time at which the domain association was last updated. The value is in ISO-8601 format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDomainAssociationResponse:
    out: GetDomainAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainAssociationArn") is not None:
        out["domain_association_arn"] = data["DomainAssociationArn"]
    else:
        out["domain_association_arn"] = ""
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("Routing") is not None:
        import capo_amplifygen3.types.routing

        out["routing"] = capo_amplifygen3.types.routing._deserialize_json(
            data["Routing"]
        )
    else:
        out["routing"] = {"$unknown": {"name": ""}}
    if data.get("DnsManagementType") is not None:
        import capo_amplifygen3.types.dns_management_type

        out["dns_management_type"] = (
            capo_amplifygen3.types.dns_management_type._deserialize_json(
                data["DnsManagementType"]
            )
        )
    else:
        import typing

        out["dns_management_type"] = typing.cast(
            "capo_amplifygen3.types.dns_management_type.DnsManagementType", ""
        )
    if data.get("DomainStatus") is not None:
        import capo_amplifygen3.types.domain_association_status

        out["domain_status"] = (
            capo_amplifygen3.types.domain_association_status._deserialize_json(
                data["DomainStatus"]
            )
        )
    else:
        import typing

        out["domain_status"] = typing.cast(
            "capo_amplifygen3.types.domain_association_status.DomainAssociationStatus",
            "",
        )
    if data.get("StatusReasonCode") is not None:
        import capo_amplifygen3.types.domain_status_reason_code

        out["status_reason_code"] = (
            capo_amplifygen3.types.domain_status_reason_code._deserialize_json(
                data["StatusReasonCode"]
            )
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("OwnershipVerificationStatus") is not None:
        import capo_amplifygen3.types.ownership_verification_status

        out["ownership_verification_status"] = (
            capo_amplifygen3.types.ownership_verification_status._deserialize_json(
                data["OwnershipVerificationStatus"]
            )
        )
    if data.get("CertificateStatus") is not None:
        import capo_amplifygen3.types.certificate_status

        out["certificate_status"] = (
            capo_amplifygen3.types.certificate_status._deserialize_json(
                data["CertificateStatus"]
            )
        )
    if data.get("DnsRecords") is not None:
        import capo_amplifygen3.types.dns_record_list

        out["dns_records"] = capo_amplifygen3.types.dns_record_list._deserialize_json(
            data["DnsRecords"]
        )
    else:
        out["dns_records"] = []
    if data.get("CreatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["created_at"] = capo_amplifygen3.types._prelude.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("UpdatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["updated_at"] = capo_amplifygen3.types._prelude.timestamp._deserialize_json(
            data["UpdatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
