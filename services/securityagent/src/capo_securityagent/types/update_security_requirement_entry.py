"""Generated from Smithy shape ``com.amazonaws.securityagent#UpdateSecurityRequirementEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.security_requirement_name


class UpdateSecurityRequirementEntry(TypedDict, closed=True):
    name: "capo_securityagent.types.security_requirement_name.SecurityRequirementName"
    """<p>The name of the security requirement to update. This is an immutable identifier and cannot be changed once the requirement is created.</p>"""
    description: NotRequired["str"]
    """<p>The updated description of the security requirement.</p>"""
    domain: NotRequired["str"]
    """<p>The updated security domain the requirement belongs to.</p>"""
    evaluation: NotRequired["str"]
    """<p>The updated evaluation criteria used to assess compliance with this requirement.</p>"""
    remediation: NotRequired["str"]
    """<p>The updated remediation steps when the requirement is not met.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateSecurityRequirementEntry) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "domain" in value:
        out["domain"] = value["domain"]
    if "evaluation" in value:
        out["evaluation"] = value["evaluation"]
    if "remediation" in value:
        out["remediation"] = value["remediation"]
    return out
