"""Generated from Smithy shape ``com.amazonaws.wellarchitected#CreateAgentProfileRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.aggregation_configurations
    import capo_wellarchitected.types.pillars
    import capo_wellarchitected.types.role_arn
    import capo_wellarchitected.types.sensitive_string
    import capo_wellarchitected.types.tags


class CreateAgentProfileRequest(TypedDict, closed=True):
    name: "str"
    """<p>The system name of the profile.</p>"""
    display_name: NotRequired[
        "capo_wellarchitected.types.sensitive_string.SensitiveString"
    ]
    """<p>The display name of the profile shown to users.</p>"""
    description: NotRequired[
        "capo_wellarchitected.types.sensitive_string.SensitiveString"
    ]
    """<p>A description of the profile.</p>"""
    business_overview: NotRequired[
        "capo_wellarchitected.types.sensitive_string.SensitiveString"
    ]
    """<p>The business overview for this profile.</p>"""
    pillars: "capo_wellarchitected.types.pillars.Pillars"
    """<p>The Amazon Web Services Well-Architected Framework pillars to associate with this profile.</p>"""
    deletion_protection: NotRequired["bool"]
    """<p>Indicates whether deletion protection is enabled for the profile.</p>"""
    execution_role_arn: "capo_wellarchitected.types.role_arn.RoleArn"
    """<p>The ARN of the IAM execution role used for recommendation actions.</p>"""
    aggregation_configuration: "capo_wellarchitected.types.aggregation_configurations.AggregationConfigurations"
    """<p>The aggregation configuration that defines which Amazon Web Services accounts and Regions to analyze.</p>"""
    client_token: NotRequired["str"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    tags: NotRequired["capo_wellarchitected.types.tags.Tags"]
    """<p>The tags to associate with the profile.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateAgentProfileRequest) -> dict:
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
    out["executionRoleArn"] = value["execution_role_arn"]
    import capo_wellarchitected.types.aggregation_configurations

    out["aggregationConfiguration"] = (
        capo_wellarchitected.types.aggregation_configurations._serialize_json(
            value["aggregation_configuration"]
        )
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "tags" in value:
        import capo_wellarchitected.types.tags

        out["tags"] = capo_wellarchitected.types.tags._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: CreateAgentProfileRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "display_name" in value:
        out["display_name"] = "*** Sensitive Data Redacted ***"
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "business_overview" in value:
        out["business_overview"] = "*** Sensitive Data Redacted ***"
    return out
