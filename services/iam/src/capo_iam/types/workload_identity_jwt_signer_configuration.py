"""Generated from Smithy shape ``com.amazonaws.iam#WorkloadIdentityJwtSignerConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.workload_identity_signer_algorithm_type


class WorkloadIdentityJwtSignerConfiguration(TypedDict, closed=True):
    key_algorithm: "capo_iam.types.workload_identity_signer_algorithm_type.workloadIdentitySignerAlgorithmType"
    """<p>The key's algorithm, for example <code>ECC_NIST_P384</code>.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: WorkloadIdentityJwtSignerConfiguration,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}KeyAlgorithm", str(value["key_algorithm"])))


def deserialize_query(el: Element) -> WorkloadIdentityJwtSignerConfiguration:
    out: WorkloadIdentityJwtSignerConfiguration = {}  # type: ignore[typeddict-item]
    child_key_algorithm = el.find("KeyAlgorithm")
    if child_key_algorithm is not None:
        out["key_algorithm"] = str(child_key_algorithm.text or "")
    else:
        out["key_algorithm"] = ""
    return out
