"""Generated from Smithy shape ``com.amazonaws.iot#DescribeCACertificateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.ca_certificate_description
    import capo_iot.types.registration_config


class DescribeCACertificateResponse(TypedDict, closed=True):
    certificate_description: NotRequired[
        "capo_iot.types.ca_certificate_description.CACertificateDescription"
    ]
    """<p>The CA certificate description.</p>"""
    registration_config: NotRequired[
        "capo_iot.types.registration_config.RegistrationConfig"
    ]
    """<p>Information about the registration configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeCACertificateResponse:
    out: DescribeCACertificateResponse = {}  # type: ignore[typeddict-item]
    if data.get("certificateDescription") is not None:
        import capo_iot.types.ca_certificate_description

        out["certificate_description"] = (
            capo_iot.types.ca_certificate_description._deserialize_json(
                data["certificateDescription"]
            )
        )
    if data.get("registrationConfig") is not None:
        import capo_iot.types.registration_config

        out["registration_config"] = (
            capo_iot.types.registration_config._deserialize_json(
                data["registrationConfig"]
            )
        )
    return out
