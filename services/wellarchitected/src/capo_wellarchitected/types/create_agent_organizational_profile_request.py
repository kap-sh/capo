"""Generated from Smithy shape ``com.amazonaws.wellarchitected#CreateAgentOrganizationalProfileRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.organizational_aggregation_configuration
    import capo_wellarchitected.types.pillars
    import capo_wellarchitected.types.sensitive_string
    import capo_wellarchitected.types.tags


class CreateAgentOrganizationalProfileRequest(TypedDict, closed=True):
    name: "str"
    """<p>The system name of the organizational profile.</p>"""
    display_name: NotRequired[
        "capo_wellarchitected.types.sensitive_string.SensitiveString"
    ]
    """<p>The display name of the organizational profile shown to users.</p>"""
    description: NotRequired[
        "capo_wellarchitected.types.sensitive_string.SensitiveString"
    ]
    """<p>A description of the organizational profile.</p>"""
    business_overview: NotRequired[
        "capo_wellarchitected.types.sensitive_string.SensitiveString"
    ]
    """<p>The business overview for this organizational profile.</p>"""
    pillars: "capo_wellarchitected.types.pillars.Pillars"
    """<p>The Amazon Web Services Well-Architected Framework pillars to associate with this organizational profile.</p>"""
    deletion_protection: NotRequired["bool"]
    """<p>Indicates whether deletion protection is enabled for the organizational profile.</p>"""
    client_token: NotRequired["str"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    organizational_aggregation_configuration: NotRequired[
        "capo_wellarchitected.types.organizational_aggregation_configuration.OrganizationalAggregationConfiguration"
    ]
    """<p>The organizational monitoring boundary. Contains organizational unit or root entries and individual account entries that define the scope for the profile.</p>"""
    tags: NotRequired["capo_wellarchitected.types.tags.Tags"]
    """<p>The tags to associate with the organizational profile.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateAgentOrganizationalProfileRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "display_name" in value:
        out["displayName"] = value["display_name"]
    if "description" in value:
        out["description"] = value["description"]
    if "business_overview" in value:
        out["businessOverview"] = value["business_overview"]
    import capo_wellarchitected.types.pillars

    out["pillars"] = capo_wellarchitected.types.pillars._serialize_json(
        value["pillars"]
    )
    if "deletion_protection" in value:
        out["deletionProtection"] = value["deletion_protection"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "organizational_aggregation_configuration" in value:
        import capo_wellarchitected.types.organizational_aggregation_configuration

        out["organizationalAggregationConfiguration"] = (
            capo_wellarchitected.types.organizational_aggregation_configuration._serialize_json(
                value["organizational_aggregation_configuration"]
            )
        )
    if "tags" in value:
        import capo_wellarchitected.types.tags

        out["tags"] = capo_wellarchitected.types.tags._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: CreateAgentOrganizationalProfileRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "display_name" in value:
        out["display_name"] = "*** Sensitive Data Redacted ***"
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "business_overview" in value:
        out["business_overview"] = "*** Sensitive Data Redacted ***"
    return out
