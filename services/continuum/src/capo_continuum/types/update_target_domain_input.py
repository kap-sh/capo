"""Generated from Smithy shape ``com.amazonaws.continuum#UpdateTargetDomainInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.domain_verification_method
    import capo_continuum.types.target_domain_id


class UpdateTargetDomainInput(TypedDict, closed=True):
    target_domain_id: "capo_continuum.types.target_domain_id.TargetDomainId"
    """<p>Unique identifier of the created target domain.</p>"""
    verification_method: (
        "capo_continuum.types.domain_verification_method.DomainVerificationMethod"
    )
    """<p>Verification method for the target domain.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateTargetDomainInput) -> dict:
    out: dict = {}
    import capo_continuum.types.domain_verification_method

    out["verificationMethod"] = (
        capo_continuum.types.domain_verification_method._serialize_json(
            value["verification_method"]
        )
    )
    return out
