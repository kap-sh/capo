"""Generated from Smithy shape ``com.amazonaws.securityagent#UpdateTargetDomainInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.domain_verification_method
    import capo_securityagent.types.target_domain_id


class UpdateTargetDomainInput(TypedDict, closed=True):
    target_domain_id: "capo_securityagent.types.target_domain_id.TargetDomainId"
    """<p>The unique identifier of the target domain to update.</p>"""
    verification_method: (
        "capo_securityagent.types.domain_verification_method.DomainVerificationMethod"
    )
    """<p>The updated verification method for the target domain.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateTargetDomainInput) -> dict:
    out: dict = {}
    out["targetDomainId"] = value["target_domain_id"]
    import capo_securityagent.types.domain_verification_method

    out["verificationMethod"] = (
        capo_securityagent.types.domain_verification_method._serialize_json(
            value["verification_method"]
        )
    )
    return out
