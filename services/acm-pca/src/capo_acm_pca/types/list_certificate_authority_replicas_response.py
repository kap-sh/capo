"""Generated from Smithy shape ``com.amazonaws.acmpca#ListCertificateAuthorityReplicasResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm_pca.types.next_token
    import capo_acm_pca.types.replicas


class ListCertificateAuthorityReplicasResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_acm_pca.types.next_token.NextToken"]
    """<p>When the list is truncated, the response includes this value. To retrieve the next page, pass it as the <code>NextToken</code> parameter in a subsequent request.</p>"""
    replicas: NotRequired["capo_acm_pca.types.replicas.Replicas"]
    """<p>Summary information about each replica of the primary CA.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListCertificateAuthorityReplicasResponse:
    out: ListCertificateAuthorityReplicasResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Replicas") is not None:
        import capo_acm_pca.types.replicas

        out["replicas"] = capo_acm_pca.types.replicas._deserialize_aws_json_1_1(
            data["Replicas"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListCertificateAuthorityReplicasResponse:
    out: ListCertificateAuthorityReplicasResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Replicas") is not None:
        import capo_acm_pca.types.replicas

        out["replicas"] = capo_acm_pca.types.replicas._deserialize_cbor(
            data["Replicas"]
        )
    return out
