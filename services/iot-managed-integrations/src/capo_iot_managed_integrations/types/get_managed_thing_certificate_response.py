"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#GetManagedThingCertificateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.certificate_pem
    import capo_iot_managed_integrations.types.managed_thing_id


class GetManagedThingCertificateResponse(TypedDict, closed=True):
    managed_thing_id: NotRequired[
        "capo_iot_managed_integrations.types.managed_thing_id.ManagedThingId"
    ]
    """<p>The identifier of the managed thing.</p>"""
    certificate_pem: NotRequired[
        "capo_iot_managed_integrations.types.certificate_pem.CertificatePem"
    ]
    """<p>The PEM-encoded certificate for the managed thing.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetManagedThingCertificateResponse:
    out: GetManagedThingCertificateResponse = {}  # type: ignore[typeddict-item]
    if data.get("ManagedThingId") is not None:
        out["managed_thing_id"] = data["ManagedThingId"]
    if data.get("CertificatePem") is not None:
        out["certificate_pem"] = data["CertificatePem"]
    return out
