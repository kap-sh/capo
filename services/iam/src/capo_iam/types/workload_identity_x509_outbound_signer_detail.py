"""Generated from Smithy shape ``com.amazonaws.iam#WorkloadIdentityX509OutboundSignerDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.date_type
    import capo_iam.types.workload_identity_outbound_signer_status_type
    import capo_iam.types.workload_identity_private_ca


class WorkloadIdentityX509OutboundSignerDetail(TypedDict, closed=True):
    configuration: NotRequired[
        "capo_iam.types.workload_identity_private_ca.WorkloadIdentityPrivateCa"
    ]
    """<p>The certificate authority that you attached, read back.</p>"""
    status: NotRequired[
        "capo_iam.types.workload_identity_outbound_signer_status_type.workloadIdentityOutboundSignerStatusType"
    ]
    """<p>The signer's status, which IAM derives from the signer's times rather than storing. For what each value means, see <a href="https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityOutboundSignerSummary.html">WorkloadIdentityOutboundSignerSummary</a>.</p>"""
    start_signing_time: NotRequired["capo_iam.types.date_type.dateType"]
    """<p>The date and time, in ISO 8601 date-time format, when the signer begins or began signing.</p>"""
    end_signing_time: NotRequired["capo_iam.types.date_type.dateType"]
    """<p>The date and time, in ISO 8601 date-time format, when the signer stops or stopped signing. Absent while the signer has no scheduled end, which is the steady state. It is set once a rotation, a disable or a delete takes the signer out of service.</p>"""
    discovery_expiration_time: NotRequired["capo_iam.types.date_type.dateType"]
    """<p>The date and time, in ISO 8601 date-time format, when the signer's trust material stops being published. Absent while the trust material stays published. Once set, it is later than <code>EndSigningTime</code>, because the trust material outlives the signing window so that credentials the signer already issued keep verifying until they expire.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: WorkloadIdentityX509OutboundSignerDetail,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "configuration" in value:
        import capo_iam.types.workload_identity_private_ca

        capo_iam.types.workload_identity_private_ca.serialize_query(
            value["configuration"], pairs, f"{key_prefix}Configuration"
        )
    if "status" in value:
        import capo_iam.types.workload_identity_outbound_signer_status_type

        capo_iam.types.workload_identity_outbound_signer_status_type.serialize_query(
            value["status"], pairs, f"{key_prefix}Status"
        )
    if "start_signing_time" in value:
        import capo_iam.types.date_type

        capo_iam.types.date_type.serialize_query(
            value["start_signing_time"], pairs, f"{key_prefix}StartSigningTime"
        )
    if "end_signing_time" in value:
        import capo_iam.types.date_type

        capo_iam.types.date_type.serialize_query(
            value["end_signing_time"], pairs, f"{key_prefix}EndSigningTime"
        )
    if "discovery_expiration_time" in value:
        import capo_iam.types.date_type

        capo_iam.types.date_type.serialize_query(
            value["discovery_expiration_time"],
            pairs,
            f"{key_prefix}DiscoveryExpirationTime",
        )


def deserialize_query(el: Element) -> WorkloadIdentityX509OutboundSignerDetail:
    out: WorkloadIdentityX509OutboundSignerDetail = {}  # type: ignore[typeddict-item]
    child_configuration = el.find("Configuration")
    if child_configuration is not None:
        import capo_iam.types.workload_identity_private_ca

        out["configuration"] = (
            capo_iam.types.workload_identity_private_ca.deserialize_query(
                child_configuration
            )
        )
    child_status = el.find("Status")
    if child_status is not None:
        import capo_iam.types.workload_identity_outbound_signer_status_type

        out["status"] = (
            capo_iam.types.workload_identity_outbound_signer_status_type.deserialize_query(
                child_status
            )
        )
    child_start_signing_time = el.find("StartSigningTime")
    if child_start_signing_time is not None:
        import capo_iam.types.date_type

        out["start_signing_time"] = capo_iam.types.date_type.deserialize_query(
            child_start_signing_time
        )
    child_end_signing_time = el.find("EndSigningTime")
    if child_end_signing_time is not None:
        import capo_iam.types.date_type

        out["end_signing_time"] = capo_iam.types.date_type.deserialize_query(
            child_end_signing_time
        )
    child_discovery_expiration_time = el.find("DiscoveryExpirationTime")
    if child_discovery_expiration_time is not None:
        import capo_iam.types.date_type

        out["discovery_expiration_time"] = capo_iam.types.date_type.deserialize_query(
            child_discovery_expiration_time
        )
    return out
