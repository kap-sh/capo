"""Generated from Smithy shape ``com.amazonaws.acm#RenewalSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.domain_validation_list
    import capo_acm.types.failure_reason
    import capo_acm.types.renewal_status
    import capo_acm.types.t_stamp


class RenewalSummary(TypedDict, closed=True):
    renewal_status: "capo_acm.types.renewal_status.RenewalStatus"
    """<p>The status of ACM's <a href="https://docs.aws.amazon.com/acm/latest/userguide/acm-renewal.html">managed renewal</a> of the certificate.</p>"""
    domain_validation_options: (
        "capo_acm.types.domain_validation_list.DomainValidationList"
    )
    """<p>Contains information about the validation of each domain name in the certificate, as it pertains to ACM's <a href="https://docs.aws.amazon.com/acm/latest/userguide/acm-renewal.html">managed renewal</a>. This is different from the initial validation that occurs as a result of the <a>RequestCertificate</a> request. This field exists only when the certificate type is <code>AMAZON_ISSUED</code>.</p>"""
    renewal_status_reason: NotRequired["capo_acm.types.failure_reason.FailureReason"]
    """<p>The reason that a renewal request was unsuccessful.</p>"""
    updated_at: "capo_acm.types.t_stamp.TStamp"
    """<p>The time at which the renewal summary was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RenewalSummary:
    out: RenewalSummary = {}  # type: ignore[typeddict-item]
    if data.get("RenewalStatus") is not None:
        import capo_acm.types.renewal_status

        out["renewal_status"] = capo_acm.types.renewal_status._deserialize_aws_json_1_1(
            data["RenewalStatus"]
        )
    else:
        import typing

        out["renewal_status"] = typing.cast(
            "capo_acm.types.renewal_status.RenewalStatus", ""
        )
    if data.get("DomainValidationOptions") is not None:
        import capo_acm.types.domain_validation_list

        out["domain_validation_options"] = (
            capo_acm.types.domain_validation_list._deserialize_aws_json_1_1(
                data["DomainValidationOptions"]
            )
        )
    else:
        out["domain_validation_options"] = []
    if data.get("RenewalStatusReason") is not None:
        import capo_acm.types.failure_reason

        out["renewal_status_reason"] = (
            capo_acm.types.failure_reason._deserialize_aws_json_1_1(
                data["RenewalStatusReason"]
            )
        )
    if data.get("UpdatedAt") is not None:
        import capo_acm.types.t_stamp

        out["updated_at"] = capo_acm.types.t_stamp._deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
