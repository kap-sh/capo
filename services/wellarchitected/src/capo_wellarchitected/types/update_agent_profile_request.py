"""Generated from Smithy shape ``com.amazonaws.wellarchitected#UpdateAgentProfileRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.agent_profile_arn
    import capo_wellarchitected.types.aggregation_configurations
    import capo_wellarchitected.types.pillars
    import capo_wellarchitected.types.role_arn
    import capo_wellarchitected.types.sensitive_string


class UpdateAgentProfileRequest(TypedDict, closed=True):
    client_token: NotRequired["str"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    profile_arn: "capo_wellarchitected.types.agent_profile_arn.AgentProfileArn"
    """<p>The Amazon Resource Name (ARN) of the profile to update.</p>"""
    display_name: NotRequired[
        "capo_wellarchitected.types.sensitive_string.SensitiveString"
    ]
    """<p>The updated display name of the profile. Omit this field to keep the current display name. A display name is required, so it cannot be cleared.</p>"""
    description: NotRequired[
        "capo_wellarchitected.types.sensitive_string.SensitiveString"
    ]
    """<p>The updated description of the profile. Omit this field to keep the current description, or supply an empty string to clear it; a cleared description is read back as absent rather than as an empty string.</p>"""
    execution_role_arn: NotRequired["capo_wellarchitected.types.role_arn.RoleArn"]
    """<p>The updated ARN of the IAM execution role. Omit this field to keep the current execution role.</p>"""
    aggregation_configuration: NotRequired[
        "capo_wellarchitected.types.aggregation_configurations.AggregationConfigurations"
    ]
    """<p>The updated aggregation configuration, as a list of per-account entries. Omit this field to keep the current entries, or supply an empty list to remove them all. The field remains set either way — an emptied configuration is read back as an empty list, not as an absent field.</p>"""
    business_overview: NotRequired[
        "capo_wellarchitected.types.sensitive_string.SensitiveString"
    ]
    """<p>The updated business overview for the profile. Omit this field to keep the current business overview, or supply an empty string to clear it; a cleared business overview is read back as absent rather than as an empty string.</p>"""
    pillars: NotRequired["capo_wellarchitected.types.pillars.Pillars"]
    """<p>The updated Amazon Web Services Well-Architected Framework pillars for the profile. Omit this field to keep the current pillars. A profile must target at least one pillar, so an empty list is rejected.</p>"""
    deletion_protection: NotRequired["bool"]
    """<p>Indicates whether deletion protection is enabled for the profile.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAgentProfileRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "display_name" in value:
        out["displayName"] = value["display_name"]
    if "description" in value:
        out["description"] = value["description"]
    if "execution_role_arn" in value:
        out["executionRoleArn"] = value["execution_role_arn"]
    if "aggregation_configuration" in value:
        import capo_wellarchitected.types.aggregation_configurations

        out["aggregationConfiguration"] = (
            capo_wellarchitected.types.aggregation_configurations._serialize_json(
                value["aggregation_configuration"]
            )
        )
    if "business_overview" in value:
        out["businessOverview"] = value["business_overview"]
    if "pillars" in value:
        import capo_wellarchitected.types.pillars

        out["pillars"] = capo_wellarchitected.types.pillars._serialize_json(
            value["pillars"]
        )
    if "deletion_protection" in value:
        out["deletionProtection"] = value["deletion_protection"]
    return out


def _redact_sensitive(value: UpdateAgentProfileRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "display_name" in value:
        out["display_name"] = "*** Sensitive Data Redacted ***"
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "business_overview" in value:
        out["business_overview"] = "*** Sensitive Data Redacted ***"
    return out
