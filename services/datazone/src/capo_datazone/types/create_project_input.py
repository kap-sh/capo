"""Generated from Smithy shape ``com.amazonaws.datazone#CreateProjectInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.description
    import capo_datazone.types.domain_id
    import capo_datazone.types.domain_unit_id
    import capo_datazone.types.environment_configuration_user_parameters_list
    import capo_datazone.types.glossary_terms
    import capo_datazone.types.project_membership_assignments
    import capo_datazone.types.project_name
    import capo_datazone.types.project_profile_id
    import capo_datazone.types.role_arn
    import capo_datazone.types.tags


class CreateProjectInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the Amazon DataZone domain in which this project is created.</p>"""
    name: "capo_datazone.types.project_name.ProjectName"
    """<p>The name of the Amazon DataZone project.</p>"""
    description: NotRequired["capo_datazone.types.description.Description"]
    """<p>The description of the Amazon DataZone project.</p>"""
    resource_tags: NotRequired["capo_datazone.types.tags.Tags"]
    """<p>The resource tags of the project.</p>"""
    glossary_terms: NotRequired["capo_datazone.types.glossary_terms.GlossaryTerms"]
    """<p>The glossary terms that can be used in this Amazon DataZone project.</p>"""
    domain_unit_id: NotRequired["capo_datazone.types.domain_unit_id.DomainUnitId"]
    """<p>The ID of the domain unit. This parameter is not required and if it is not specified, then the project is created at the root domain unit level.</p>"""
    project_profile_id: NotRequired[
        "capo_datazone.types.project_profile_id.ProjectProfileId"
    ]
    """<p>The ID of the project profile.</p>"""
    user_parameters: NotRequired[
        "capo_datazone.types.environment_configuration_user_parameters_list.EnvironmentConfigurationUserParametersList"
    ]
    """<p>The user parameters of the project.</p>"""
    project_category: NotRequired["str"]
    """<p>The category of the project. Set to 'ADMIN' designates this as an administrative project for the Amazon DataZone domain.</p>"""
    project_execution_role: NotRequired["capo_datazone.types.role_arn.RoleArn"]
    """<p>The default project IAM role that is used to access project resources and run computes such as Glue and Sagemaker.</p>"""
    membership_assignments: NotRequired[
        "capo_datazone.types.project_membership_assignments.ProjectMembershipAssignments"
    ]
    """<p>The members to be assigned to the project.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateProjectInput) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "resource_tags" in value:
        import capo_datazone.types.tags

        out["resourceTags"] = capo_datazone.types.tags._serialize_json(
            value["resource_tags"]
        )
    if "glossary_terms" in value:
        import capo_datazone.types.glossary_terms

        out["glossaryTerms"] = capo_datazone.types.glossary_terms._serialize_json(
            value["glossary_terms"]
        )
    if "domain_unit_id" in value:
        out["domainUnitId"] = value["domain_unit_id"]
    if "project_profile_id" in value:
        out["projectProfileId"] = value["project_profile_id"]
    if "user_parameters" in value:
        import capo_datazone.types.environment_configuration_user_parameters_list

        out["userParameters"] = (
            capo_datazone.types.environment_configuration_user_parameters_list._serialize_json(
                value["user_parameters"]
            )
        )
    if "project_category" in value:
        out["projectCategory"] = value["project_category"]
    if "project_execution_role" in value:
        out["projectExecutionRole"] = value["project_execution_role"]
    if "membership_assignments" in value:
        import capo_datazone.types.project_membership_assignments

        out["membershipAssignments"] = (
            capo_datazone.types.project_membership_assignments._serialize_json(
                value["membership_assignments"]
            )
        )
    return out


def _redact_sensitive(value: CreateProjectInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "user_parameters" in value:
        import capo_datazone.types.environment_configuration_user_parameters_list

        out["user_parameters"] = (
            capo_datazone.types.environment_configuration_user_parameters_list._redact_sensitive(
                value["user_parameters"]
            )
        )
    return out
