"""Generated from Smithy shape ``com.amazonaws.rtbfabric#GetCertificateAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.acm_certificate_arn
    import capo_rtbfabric.types.gateway_id


class GetCertificateAssociationRequest(TypedDict, closed=True):
    gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId"
    """<p>The unique identifier of the gateway.</p>"""
    acm_certificate_arn: "capo_rtbfabric.types.acm_certificate_arn.AcmCertificateArn"
    """<p>The Amazon Resource Name (ARN) of the ACM certificate.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetCertificateAssociationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetCertificateAssociationRequest:
    out: GetCertificateAssociationRequest = {}  # type: ignore[typeddict-item]
    if data.get("gatewayId") is not None:
        out["gateway_id"] = data["gatewayId"]
    else:
        out["gateway_id"] = ""
    if data.get("acmCertificateArn") is not None:
        out["acm_certificate_arn"] = data["acmCertificateArn"]
    else:
        out["acm_certificate_arn"] = ""
    return out
