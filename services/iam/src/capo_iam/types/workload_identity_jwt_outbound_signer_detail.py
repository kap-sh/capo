"""Generated from Smithy shape ``com.amazonaws.iam#WorkloadIdentityJwtOutboundSignerDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.date_type
    import capo_iam.types.workload_identity_jwt_signer_configuration
    import capo_iam.types.workload_identity_signer_algorithm_type


class WorkloadIdentityJwtOutboundSignerDetail(TypedDict, closed=True):
    signing_algorithm: NotRequired[
        "capo_iam.types.workload_identity_signer_algorithm_type.workloadIdentitySignerAlgorithmType"
    ]
    """<p>The JSON Web Signature (JWS) algorithm, <code>alg</code>, that the key signs under. It matches both the <code>alg</code> header of the credentials this key issues and the <code>alg</code> of its JWKS entry.</p>"""
    configuration: NotRequired[
        "capo_iam.types.workload_identity_jwt_signer_configuration.WorkloadIdentityJwtSignerConfiguration"
    ]
    """<p>The key's own configuration.</p>"""
    start_signing_time: NotRequired["capo_iam.types.date_type.dateType"]
    """<p>The date and time, in ISO 8601 date-time format, when the provider was created. These keys sign from the moment the provider exists, with no propagation wait.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: WorkloadIdentityJwtOutboundSignerDetail,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "signing_algorithm" in value:
        pairs.append((f"{key_prefix}SigningAlgorithm", str(value["signing_algorithm"])))
    if "configuration" in value:
        import capo_iam.types.workload_identity_jwt_signer_configuration

        capo_iam.types.workload_identity_jwt_signer_configuration.serialize_query(
            value["configuration"], pairs, f"{key_prefix}Configuration"
        )
    if "start_signing_time" in value:
        import capo_iam.types.date_type

        capo_iam.types.date_type.serialize_query(
            value["start_signing_time"], pairs, f"{key_prefix}StartSigningTime"
        )


def deserialize_query(el: Element) -> WorkloadIdentityJwtOutboundSignerDetail:
    out: WorkloadIdentityJwtOutboundSignerDetail = {}  # type: ignore[typeddict-item]
    child_signing_algorithm = el.find("SigningAlgorithm")
    if child_signing_algorithm is not None:
        out["signing_algorithm"] = str(child_signing_algorithm.text or "")
    child_configuration = el.find("Configuration")
    if child_configuration is not None:
        import capo_iam.types.workload_identity_jwt_signer_configuration

        out["configuration"] = (
            capo_iam.types.workload_identity_jwt_signer_configuration.deserialize_query(
                child_configuration
            )
        )
    child_start_signing_time = el.find("StartSigningTime")
    if child_start_signing_time is not None:
        import capo_iam.types.date_type

        out["start_signing_time"] = capo_iam.types.date_type.deserialize_query(
            child_start_signing_time
        )
    return out
