"""Generated from Smithy shape ``com.amazonaws.iotwireless#AssociateWirelessGatewayWithCertificateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.iot_certificate_id


class AssociateWirelessGatewayWithCertificateResponse(TypedDict, closed=True):
    iot_certificate_id: NotRequired[
        "capo_iot_wireless.types.iot_certificate_id.IotCertificateId"
    ]
    """<p>The ID of the certificate associated with the wireless gateway.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociateWirelessGatewayWithCertificateResponse:
    out: AssociateWirelessGatewayWithCertificateResponse = {}  # type: ignore[typeddict-item]
    if data.get("IotCertificateId") is not None:
        out["iot_certificate_id"] = data["IotCertificateId"]
    return out
