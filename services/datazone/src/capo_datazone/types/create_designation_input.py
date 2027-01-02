"""Generated from Smithy shape ``com.amazonaws.datazone#CreateDesignationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.cedar_designation_policy
    import capo_datazone.types.description
    import capo_datazone.types.designation_name
    import capo_datazone.types.domain_id


class CreateDesignationInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The identifier of the Amazon DataZone domain in which the designation is created.</p>"""
    name: "capo_datazone.types.designation_name.DesignationName"
    """<p>The name of the designation. The name must be unique within the domain.</p>"""
    description: NotRequired["capo_datazone.types.description.Description"]
    """<p>A human-readable description of the designation and its intended use.</p>"""
    policy: "capo_datazone.types.cedar_designation_policy.CedarDesignationPolicy"
    """<p>The Cedar permit policy that defines the actions holders of this designation are allowed to perform.</p>"""
    deletion_protection: NotRequired["bool"]
    """<p>Specifies whether deletion protection is enabled for this designation. Defaults to <code>true</code> when omitted. When enabled, <code>DeleteDesignation</code> is rejected until protection is disabled through <code>UpdateDesignation</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDesignationInput) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    out["policy"] = value["policy"]
    if "deletion_protection" in value:
        out["deletionProtection"] = value["deletion_protection"]
    return out


def _redact_sensitive(value: CreateDesignationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
