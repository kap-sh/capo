"""Generated from Smithy shape ``com.amazonaws.iot#RegisterThingResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.certificate_pem
    import capo_iot.types.resource_arns


class RegisterThingResponse(TypedDict, closed=True):
    certificate_pem: NotRequired["capo_iot.types.certificate_pem.CertificatePem"]
    """<p>The certificate data, in PEM format.</p>"""
    resource_arns: NotRequired["capo_iot.types.resource_arns.ResourceArns"]
    """<p>ARNs for the generated resources.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegisterThingResponse:
    out: RegisterThingResponse = {}  # type: ignore[typeddict-item]
    if data.get("certificatePem") is not None:
        out["certificate_pem"] = data["certificatePem"]
    if data.get("resourceArns") is not None:
        import capo_iot.types.resource_arns

        out["resource_arns"] = capo_iot.types.resource_arns._deserialize_json(
            data["resourceArns"]
        )
    return out
