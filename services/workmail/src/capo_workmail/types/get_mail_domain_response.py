"""Generated from Smithy shape ``com.amazonaws.workmail#GetMailDomainResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.boolean
    import capo_workmail.types.dns_record_verification_status
    import capo_workmail.types.dns_records


class GetMailDomainResponse(TypedDict, closed=True):
    records: NotRequired["capo_workmail.types.dns_records.DnsRecords"]
    """<p>A list of the DNS records that WorkMail recommends adding in your DNS provider for the best user experience. The records configure your domain with DMARC, SPF, DKIM, and direct incoming email traffic to SES. See admin guide for more details.</p>"""
    is_test_domain: "capo_workmail.types.boolean.Boolean"
    """<p>Specifies whether the domain is a test domain provided by WorkMail, or a custom domain.</p>"""
    is_default: "capo_workmail.types.boolean.Boolean"
    """<p>Specifies whether the domain is the default domain for your organization.</p>"""
    ownership_verification_status: NotRequired[
        "capo_workmail.types.dns_record_verification_status.DnsRecordVerificationStatus"
    ]
    """<p> Indicates the status of the domain ownership verification.</p>"""
    dkim_verification_status: NotRequired[
        "capo_workmail.types.dns_record_verification_status.DnsRecordVerificationStatus"
    ]
    """<p>Indicates the status of a DKIM verification.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetMailDomainResponse:
    out: GetMailDomainResponse = {}  # type: ignore[typeddict-item]
    if data.get("Records") is not None:
        import capo_workmail.types.dns_records

        out["records"] = capo_workmail.types.dns_records._deserialize_aws_json_1_1(
            data["Records"]
        )
    if data.get("IsTestDomain") is not None:
        out["is_test_domain"] = data["IsTestDomain"]
    else:
        out["is_test_domain"] = False
    if data.get("IsDefault") is not None:
        out["is_default"] = data["IsDefault"]
    else:
        out["is_default"] = False
    if data.get("OwnershipVerificationStatus") is not None:
        import capo_workmail.types.dns_record_verification_status

        out["ownership_verification_status"] = (
            capo_workmail.types.dns_record_verification_status._deserialize_aws_json_1_1(
                data["OwnershipVerificationStatus"]
            )
        )
    if data.get("DkimVerificationStatus") is not None:
        import capo_workmail.types.dns_record_verification_status

        out["dkim_verification_status"] = (
            capo_workmail.types.dns_record_verification_status._deserialize_aws_json_1_1(
                data["DkimVerificationStatus"]
            )
        )
    return out
