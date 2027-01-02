"""Generated from Smithy shape ``com.amazonaws.wellarchitected#GetAgentProfileResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_wellarchitected.types.agent_profile_arn
    import capo_wellarchitected.types.aggregation_configurations
    import capo_wellarchitected.types.field_errors
    import capo_wellarchitected.types.organizational_aggregation_configuration
    import capo_wellarchitected.types.pillars
    import capo_wellarchitected.types.profile_type
    import capo_wellarchitected.types.role_arn
    import capo_wellarchitected.types.sensitive_string
    import capo_wellarchitected.types.tags


class GetAgentProfileResponse(TypedDict, closed=True):
    name: "str"
    """<p>The system name of the profile.</p>"""
    display_name: NotRequired[
        "capo_wellarchitected.types.sensitive_string.SensitiveString"
    ]
    """<p>The display name of the profile.</p>"""
    description: NotRequired[
        "capo_wellarchitected.types.sensitive_string.SensitiveString"
    ]
    """<p>A description of the profile.</p>"""
    business_overview: NotRequired[
        "capo_wellarchitected.types.sensitive_string.SensitiveString"
    ]
    """<p>The business overview of the profile.</p>"""
    pillars: NotRequired["capo_wellarchitected.types.pillars.Pillars"]
    """<p>The Amazon Web Services Well-Architected Framework pillars associated with the profile. Not present for basic profiles.</p>"""
    deletion_protection: "bool"
    """<p>Indicates whether deletion protection is enabled.</p>"""
    profile_type: NotRequired["capo_wellarchitected.types.profile_type.ProfileType"]
    """<p>The type of the profile.</p>"""
    execution_role_arn: NotRequired["capo_wellarchitected.types.role_arn.RoleArn"]
    """<p>The ARN of the IAM execution role. Not present for basic profiles.</p>"""
    aggregation_configuration: NotRequired[
        "capo_wellarchitected.types.aggregation_configurations.AggregationConfigurations"
    ]
    """<p>The aggregation configuration. Not present for basic profiles.</p>"""
    arn: "capo_wellarchitected.types.agent_profile_arn.AgentProfileArn"
    """<p>The Amazon Resource Name (ARN) of the profile.</p>"""
    eligible_for_scheduled_generation: NotRequired["bool"]
    """<p>Indicates whether the profile is valid for scheduled recommendation generation.</p>"""
    eligible_for_architecture_generation: NotRequired["bool"]
    """<p>Indicates whether the profile is valid for manual architecture generation.</p>"""
    field_errors: NotRequired["capo_wellarchitected.types.field_errors.FieldErrors"]
    """<p>A map of field paths to error messages for invalid or missing input fields.</p>"""
    tags: NotRequired["capo_wellarchitected.types.tags.Tags"]
    """<p>The tags associated with the profile.</p>"""
    created_by: "str"
    """<p>The identifier of the user or system that created this profile.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when the profile was created.</p>"""
    last_modified_by: NotRequired["str"]
    """<p>The identifier of the user or system that last modified this profile.</p>"""
    last_modified_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the profile was last modified.</p>"""
    organizational_aggregation_configuration: NotRequired[
        "capo_wellarchitected.types.organizational_aggregation_configuration.OrganizationalAggregationConfiguration"
    ]
    """<p>The organizational monitoring boundary. Present only for organizational profiles.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAgentProfileResponse:
    out: GetAgentProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("businessOverview") is not None:
        out["business_overview"] = data["businessOverview"]
    if data.get("pillars") is not None:
        import capo_wellarchitected.types.pillars

        out["pillars"] = capo_wellarchitected.types.pillars._deserialize_json(
            data["pillars"]
        )
    if data.get("deletionProtection") is not None:
        out["deletion_protection"] = data["deletionProtection"]
    else:
        out["deletion_protection"] = True
    if data.get("profileType") is not None:
        import capo_wellarchitected.types.profile_type

        out["profile_type"] = capo_wellarchitected.types.profile_type._deserialize_json(
            data["profileType"]
        )
    if data.get("executionRoleArn") is not None:
        out["execution_role_arn"] = data["executionRoleArn"]
    if data.get("aggregationConfiguration") is not None:
        import capo_wellarchitected.types.aggregation_configurations

        out["aggregation_configuration"] = (
            capo_wellarchitected.types.aggregation_configurations._deserialize_json(
                data["aggregationConfiguration"]
            )
        )
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("eligibleForScheduledGeneration") is not None:
        out["eligible_for_scheduled_generation"] = data[
            "eligibleForScheduledGeneration"
        ]
    if data.get("eligibleForArchitectureGeneration") is not None:
        out["eligible_for_architecture_generation"] = data[
            "eligibleForArchitectureGeneration"
        ]
    if data.get("fieldErrors") is not None:
        import capo_wellarchitected.types.field_errors

        out["field_errors"] = capo_wellarchitected.types.field_errors._deserialize_json(
            data["fieldErrors"]
        )
    if data.get("tags") is not None:
        import capo_wellarchitected.types.tags

        out["tags"] = capo_wellarchitected.types.tags._deserialize_json(data["tags"])
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    else:
        out["created_by"] = ""
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("lastModifiedBy") is not None:
        out["last_modified_by"] = data["lastModifiedBy"]
    if data.get("lastModifiedAt") is not None:
        import datetime

        out["last_modified_at"] = datetime.datetime.fromisoformat(
            data["lastModifiedAt"].replace("Z", "+00:00")
        )
    if data.get("organizationalAggregationConfiguration") is not None:
        import capo_wellarchitected.types.organizational_aggregation_configuration

        out["organizational_aggregation_configuration"] = (
            capo_wellarchitected.types.organizational_aggregation_configuration._deserialize_json(
                data["organizationalAggregationConfiguration"]
            )
        )
    return out


def _redact_sensitive(value: GetAgentProfileResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "display_name" in value:
        out["display_name"] = "*** Sensitive Data Redacted ***"
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "business_overview" in value:
        out["business_overview"] = "*** Sensitive Data Redacted ***"
    return out
