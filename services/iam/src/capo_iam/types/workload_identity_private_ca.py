"""Generated from Smithy shape ``com.amazonaws.iam#WorkloadIdentityPrivateCa``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.account_id_type
    import capo_iam.types.workload_identity_certificate_authority_id_type


class WorkloadIdentityPrivateCa(TypedDict, closed=True):
    certificate_authority_id: "capo_iam.types.workload_identity_certificate_authority_id_type.workloadIdentityCertificateAuthorityIdType"
    """<p>The certificate authority's ID, which is the last segment of its Amazon Resource Name (ARN), for example <code>a1b2c3d4-5678-90ab-cdef-EXAMPLE11111</code>. IAM looks the certificate authority up in the Amazon Web Services Region of the IAM endpoint you call.</p>"""
    account_id: "capo_iam.types.account_id_type.accountIdType"
    """<p>The account that owns the certificate authority. You must specify it even when the certificate authority is in your own account.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: WorkloadIdentityPrivateCa, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (f"{key_prefix}CertificateAuthorityId", str(value["certificate_authority_id"]))
    )
    pairs.append((f"{key_prefix}AccountId", str(value["account_id"])))


def _deserialize_query(el: Element) -> WorkloadIdentityPrivateCa:
    out: WorkloadIdentityPrivateCa = {}  # type: ignore[typeddict-item]
    child_certificate_authority_id = el.find("CertificateAuthorityId")
    if child_certificate_authority_id is not None:
        out["certificate_authority_id"] = str(child_certificate_authority_id.text or "")
    else:
        out["certificate_authority_id"] = ""
    child_account_id = el.find("AccountId")
    if child_account_id is not None:
        out["account_id"] = str(child_account_id.text or "")
    else:
        out["account_id"] = ""
    return out
