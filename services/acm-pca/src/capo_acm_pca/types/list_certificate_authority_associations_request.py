"""Generated from Smithy shape ``com.amazonaws.acmpca#ListCertificateAuthorityAssociationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm_pca.types.arn
    import capo_acm_pca.types.max_results
    import capo_acm_pca.types.next_token


class ListCertificateAuthorityAssociationsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_acm_pca.types.max_results.MaxResults"]
    """<p>Use this parameter when paginating results to specify the maximum number of associations to return in the response on each page. If additional associations exist beyond the number you specify, the <code>NextToken</code> element is sent in the response. Use this <code>NextToken</code> value in a subsequent request to retrieve additional associations.</p>"""
    next_token: NotRequired["capo_acm_pca.types.next_token.NextToken"]
    """<p>Use this parameter when paginating results in a subsequent request after you receive a response with truncated results. Set it to the value of the <code>NextToken</code> parameter from the response you just received.</p>"""
    certificate_authority_arn: "capo_acm_pca.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the service-affiliated private CA whose associations you want to list.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListCertificateAuthorityAssociationsRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    out["CertificateAuthorityArn"] = value["certificate_authority_arn"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListCertificateAuthorityAssociationsRequest:
    out: ListCertificateAuthorityAssociationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("CertificateAuthorityArn") is not None:
        out["certificate_authority_arn"] = data["CertificateAuthorityArn"]
    else:
        out["certificate_authority_arn"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListCertificateAuthorityAssociationsRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    out["CertificateAuthorityArn"] = value["certificate_authority_arn"]
    return out


def deserialize_cbor(data: dict) -> ListCertificateAuthorityAssociationsRequest:
    out: ListCertificateAuthorityAssociationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("CertificateAuthorityArn") is not None:
        out["certificate_authority_arn"] = data["CertificateAuthorityArn"]
    else:
        out["certificate_authority_arn"] = ""
    return out
