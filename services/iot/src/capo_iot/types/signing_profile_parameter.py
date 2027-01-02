"""Generated from Smithy shape ``com.amazonaws.iot#SigningProfileParameter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.certificate_arn
    import capo_iot.types.certificate_path_on_device
    import capo_iot.types.platform


class SigningProfileParameter(TypedDict, closed=True):
    certificate_arn: NotRequired["capo_iot.types.certificate_arn.CertificateArn"]
    """<p>Certificate ARN.</p>"""
    platform: NotRequired["capo_iot.types.platform.Platform"]
    """<p>The hardware platform of your device.</p>"""
    certificate_path_on_device: NotRequired[
        "capo_iot.types.certificate_path_on_device.CertificatePathOnDevice"
    ]
    """<p>The location of the code-signing certificate on your device.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SigningProfileParameter) -> dict:
    out: dict = {}
    if "certificate_arn" in value:
        out["certificateArn"] = value["certificate_arn"]
    if "platform" in value:
        out["platform"] = value["platform"]
    if "certificate_path_on_device" in value:
        out["certificatePathOnDevice"] = value["certificate_path_on_device"]
    return out


def _deserialize_json(data: dict) -> SigningProfileParameter:
    out: SigningProfileParameter = {}  # type: ignore[typeddict-item]
    if data.get("certificateArn") is not None:
        out["certificate_arn"] = data["certificateArn"]
    if data.get("platform") is not None:
        out["platform"] = data["platform"]
    if data.get("certificatePathOnDevice") is not None:
        out["certificate_path_on_device"] = data["certificatePathOnDevice"]
    return out
