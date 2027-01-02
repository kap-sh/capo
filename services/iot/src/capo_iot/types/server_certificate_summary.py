"""Generated from Smithy shape ``com.amazonaws.iot#ServerCertificateSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.acm_certificate_arn
    import capo_iot.types.server_certificate_status
    import capo_iot.types.server_certificate_status_detail


class ServerCertificateSummary(TypedDict, closed=True):
    server_certificate_arn: NotRequired[
        "capo_iot.types.acm_certificate_arn.AcmCertificateArn"
    ]
    """<p>The ARN of the server certificate.</p>"""
    server_certificate_status: NotRequired[
        "capo_iot.types.server_certificate_status.ServerCertificateStatus"
    ]
    """<p>The status of the server certificate.</p>"""
    server_certificate_status_detail: NotRequired[
        "capo_iot.types.server_certificate_status_detail.ServerCertificateStatusDetail"
    ]
    """<p>Details that explain the status of the server certificate.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServerCertificateSummary:
    out: ServerCertificateSummary = {}  # type: ignore[typeddict-item]
    if data.get("serverCertificateArn") is not None:
        out["server_certificate_arn"] = data["serverCertificateArn"]
    if data.get("serverCertificateStatus") is not None:
        import capo_iot.types.server_certificate_status

        out["server_certificate_status"] = (
            capo_iot.types.server_certificate_status._deserialize_json(
                data["serverCertificateStatus"]
            )
        )
    if data.get("serverCertificateStatusDetail") is not None:
        out["server_certificate_status_detail"] = data["serverCertificateStatusDetail"]
    return out
