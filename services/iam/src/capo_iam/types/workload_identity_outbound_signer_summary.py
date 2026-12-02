"""Generated from Smithy shape ``com.amazonaws.iam#WorkloadIdentityOutboundSignerSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.date_type
    import capo_iam.types.workload_identity_outbound_signer_detail_configuration
    import capo_iam.types.workload_identity_outbound_signer_status_type
    import capo_iam.types.workload_identity_outbound_signer_type_type
    import capo_iam.types.workload_identity_signer_algorithm_type


class WorkloadIdentityOutboundSignerSummary(TypedDict, closed=True):
    signer_type: "capo_iam.types.workload_identity_outbound_signer_type_type.workloadIdentityOutboundSignerTypeType"
    """<p>The credential format of the signer. It is also the value you pass to <a href="https://docs.aws.amazon.com/IAM/latest/APIReference/API_DisableWorkloadIdentityProviderOutboundSigner.html">DisableWorkloadIdentityProviderOutboundSigner</a> or <a href="https://docs.aws.amazon.com/IAM/latest/APIReference/API_EnableWorkloadIdentityProviderOutboundSigner.html">EnableWorkloadIdentityProviderOutboundSigner</a> to act on the signers of that format.</p>"""
    configuration: NotRequired[
        "capo_iam.types.workload_identity_outbound_signer_detail_configuration.WorkloadIdentityOutboundSignerDetailConfiguration"
    ]
    """<p>The signer's authority. The <code>X509</code> member is set for X.509 signers and the <code>Jwt</code> member for JWT signers.</p>"""
    status: NotRequired[
        "capo_iam.types.workload_identity_outbound_signer_status_type.workloadIdentityOutboundSignerStatusType"
    ]
    """<p>The signer's status. IAM calculates it from the signer's times rather than storing it. The start time counts as inside the signing window and the end time as outside it. Returned for X.509 signers only.</p> <ul> <li> <p> <code>IN_TRANSITION</code> – Attached, but <code>StartSigningTime</code> has not arrived. IAM publishes the signer's trust material so that verifiers can obtain it before the signer starts signing.</p> </li> <li> <p> <code>ACTIVE</code> – Signing new credentials. This is the only status that issues credentials.</p> </li> <li> <p> <code>VALIDATING</code> – No longer signing, but IAM still publishes the signer's trust material, so credentials it issued still verify.</p> </li> <li> <p> <code>INACTIVE</code> – Retired. The signer neither signs nor verifies.</p> </li> </ul>"""
    signing_algorithm: NotRequired[
        "capo_iam.types.workload_identity_signer_algorithm_type.workloadIdentitySignerAlgorithmType"
    ]
    """<p>The JSON Web Signature (JWS) algorithm, <code>alg</code>, that the signer uses. Returned for JWT signers only.</p>"""
    start_signing_time: "capo_iam.types.date_type.dateType"
    """<p>The date and time, in ISO 8601 date-time format, when the signer starts or started signing. For JWT signers, this is when the provider was created.</p>"""
    end_signing_time: NotRequired["capo_iam.types.date_type.dateType"]
    """<p>The date and time, in ISO 8601 date-time format, when the signer stops or stopped signing. Absent while there is no end to the signing window. Returned for X.509 signers only.</p>"""
    discovery_expiration_time: NotRequired["capo_iam.types.date_type.dateType"]
    """<p>The date and time, in ISO 8601 date-time format, when the signer's trust material stops being published. Absent while the trust material remains published. Returned for X.509 signers only.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: WorkloadIdentityOutboundSignerSummary,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    import capo_iam.types.workload_identity_outbound_signer_type_type

    capo_iam.types.workload_identity_outbound_signer_type_type.serialize_query(
        value["signer_type"], pairs, f"{key_prefix}SignerType"
    )
    if "configuration" in value:
        import capo_iam.types.workload_identity_outbound_signer_detail_configuration

        capo_iam.types.workload_identity_outbound_signer_detail_configuration.serialize_query(
            value["configuration"], pairs, f"{key_prefix}Configuration"
        )
    if "status" in value:
        import capo_iam.types.workload_identity_outbound_signer_status_type

        capo_iam.types.workload_identity_outbound_signer_status_type.serialize_query(
            value["status"], pairs, f"{key_prefix}Status"
        )
    if "signing_algorithm" in value:
        pairs.append((f"{key_prefix}SigningAlgorithm", str(value["signing_algorithm"])))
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


def deserialize_query(el: Element) -> WorkloadIdentityOutboundSignerSummary:
    out: WorkloadIdentityOutboundSignerSummary = {}  # type: ignore[typeddict-item]
    child_signer_type = el.find("SignerType")
    if child_signer_type is not None:
        import capo_iam.types.workload_identity_outbound_signer_type_type

        out["signer_type"] = (
            capo_iam.types.workload_identity_outbound_signer_type_type.deserialize_query(
                child_signer_type
            )
        )
    else:
        import typing

        out["signer_type"] = typing.cast(
            "capo_iam.types.workload_identity_outbound_signer_type_type.workloadIdentityOutboundSignerTypeType",
            "",
        )
    child_configuration = el.find("Configuration")
    if child_configuration is not None:
        import capo_iam.types.workload_identity_outbound_signer_detail_configuration

        out["configuration"] = (
            capo_iam.types.workload_identity_outbound_signer_detail_configuration.deserialize_query(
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
    child_signing_algorithm = el.find("SigningAlgorithm")
    if child_signing_algorithm is not None:
        out["signing_algorithm"] = str(child_signing_algorithm.text or "")
    child_start_signing_time = el.find("StartSigningTime")
    if child_start_signing_time is not None:
        import capo_iam.types.date_type

        out["start_signing_time"] = capo_iam.types.date_type.deserialize_query(
            child_start_signing_time
        )
    else:
        import datetime

        out["start_signing_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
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
