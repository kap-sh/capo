"""Generated from Smithy shape ``com.amazonaws.securityagent#CreateSecurityRequirementEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.security_requirement_name


class CreateSecurityRequirementEntry(TypedDict, closed=True):
    name: "capo_securityagent.types.security_requirement_name.SecurityRequirementName"
    """<p>The name of the security requirement.</p>"""
    description: "str"
    """<p>A description of the security requirement.</p>"""
    domain: "str"
    """<p>The security domain the requirement belongs to.</p>"""
    evaluation: "str"
    """<p>The evaluation criteria used to assess compliance with this requirement.</p>"""
    remediation: NotRequired["str"]
    """<p>The recommended remediation steps when the requirement is not met.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateSecurityRequirementEntry) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["description"] = value["description"]
    out["domain"] = value["domain"]
    out["evaluation"] = value["evaluation"]
    if "remediation" in value:
        out["remediation"] = value["remediation"]
    return out
