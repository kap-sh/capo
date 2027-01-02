"""Generated from Smithy shape ``com.amazonaws.iot#UpdateCACertificateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.auto_registration_status
    import capo_iot.types.ca_certificate_status
    import capo_iot.types.certificate_id
    import capo_iot.types.registration_config
    import capo_iot.types.remove_auto_registration


class UpdateCACertificateRequest(TypedDict, closed=True):
    certificate_id: "capo_iot.types.certificate_id.CertificateId"
    """<p>The CA certificate identifier.</p>"""
    new_status: NotRequired["capo_iot.types.ca_certificate_status.CACertificateStatus"]
    """<p>The updated status of the CA certificate.</p> <p> <b>Note:</b> The status value REGISTER_INACTIVE is deprecated and should not be used.</p>"""
    new_auto_registration_status: NotRequired[
        "capo_iot.types.auto_registration_status.AutoRegistrationStatus"
    ]
    """<p>The new value for the auto registration status. Valid values are: "ENABLE" or "DISABLE".</p>"""
    registration_config: NotRequired[
        "capo_iot.types.registration_config.RegistrationConfig"
    ]
    """<p>Information about the registration configuration.</p>"""
    remove_auto_registration: NotRequired[
        "capo_iot.types.remove_auto_registration.RemoveAutoRegistration"
    ]
    """<p>If true, removes auto registration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateCACertificateRequest) -> dict:
    out: dict = {}
    if "registration_config" in value:
        import capo_iot.types.registration_config

        out["registrationConfig"] = capo_iot.types.registration_config._serialize_json(
            value["registration_config"]
        )
    if "remove_auto_registration" in value:
        out["removeAutoRegistration"] = value["remove_auto_registration"]
    return out
