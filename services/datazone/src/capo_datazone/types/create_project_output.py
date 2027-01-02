"""Generated from Smithy shape ``com.amazonaws.datazone#CreateProjectOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_datazone.types.created_by
    import capo_datazone.types.description
    import capo_datazone.types.domain_id
    import capo_datazone.types.domain_unit_id
    import capo_datazone.types.environment_configuration_user_parameters_list
    import capo_datazone.types.environment_deployment_details
    import capo_datazone.types.failure_reasons
    import capo_datazone.types.glossary_terms
    import capo_datazone.types.project_id
    import capo_datazone.types.project_name
    import capo_datazone.types.project_profile_id
    import capo_datazone.types.project_status
    import capo_datazone.types.resource_tags


class CreateProjectOutput(TypedDict, closed=True):
    domain_id: "capo_datazone.types.domain_id.DomainId"
    """<p>The identifier of the Amazon DataZone domain in which the project was created.</p>"""
    id: "capo_datazone.types.project_id.ProjectId"
    """<p>The ID of the Amazon DataZone project.</p>"""
    name: "capo_datazone.types.project_name.ProjectName"
    """<p>The name of the project.</p>"""
    description: NotRequired["capo_datazone.types.description.Description"]
    """<p>The description of the project.</p>"""
    project_status: NotRequired["capo_datazone.types.project_status.ProjectStatus"]
    """<p>The status of the Amazon DataZone project that was created.</p>"""
    failure_reasons: NotRequired["capo_datazone.types.failure_reasons.FailureReasons"]
    """<p>Specifies the error message that is returned if the operation cannot be successfully completed.</p>"""
    created_by: "capo_datazone.types.created_by.CreatedBy"
    """<p>The Amazon DataZone user who created the project.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The timestamp of when the project was created.</p>"""
    last_updated_at: NotRequired["datetime.datetime"]
    """<p>The timestamp of when the project was last updated.</p>"""
    resource_tags: NotRequired["capo_datazone.types.resource_tags.ResourceTags"]
    """<p>The resource tags of the project.</p>"""
    glossary_terms: NotRequired["capo_datazone.types.glossary_terms.GlossaryTerms"]
    """<p>The glossary terms that can be used in the project.</p>"""
    domain_unit_id: NotRequired["capo_datazone.types.domain_unit_id.DomainUnitId"]
    """<p>The ID of the domain unit.</p>"""
    project_profile_id: NotRequired[
        "capo_datazone.types.project_profile_id.ProjectProfileId"
    ]
    """<p>The project profile ID.</p>"""
    user_parameters: NotRequired[
        "capo_datazone.types.environment_configuration_user_parameters_list.EnvironmentConfigurationUserParametersList"
    ]
    """<p>The user parameters of the project.</p>"""
    environment_deployment_details: NotRequired[
        "capo_datazone.types.environment_deployment_details.EnvironmentDeploymentDetails"
    ]
    """<p>The environment deployment details.</p>"""
    project_category: NotRequired["str"]
    """<p>The category of the project.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateProjectOutput:
    out: CreateProjectOutput = {}  # type: ignore[typeddict-item]
    if data.get("domainId") is not None:
        out["domain_id"] = data["domainId"]
    else:
        out["domain_id"] = ""
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("projectStatus") is not None:
        import capo_datazone.types.project_status

        out["project_status"] = capo_datazone.types.project_status._deserialize_json(
            data["projectStatus"]
        )
    if data.get("failureReasons") is not None:
        import capo_datazone.types.failure_reasons

        out["failure_reasons"] = capo_datazone.types.failure_reasons._deserialize_json(
            data["failureReasons"]
        )
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    else:
        out["created_by"] = ""
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    if data.get("lastUpdatedAt") is not None:
        import datetime

        out["last_updated_at"] = datetime.datetime.fromisoformat(
            data["lastUpdatedAt"].replace("Z", "+00:00")
        )
    if data.get("resourceTags") is not None:
        import capo_datazone.types.resource_tags

        out["resource_tags"] = capo_datazone.types.resource_tags._deserialize_json(
            data["resourceTags"]
        )
    if data.get("glossaryTerms") is not None:
        import capo_datazone.types.glossary_terms

        out["glossary_terms"] = capo_datazone.types.glossary_terms._deserialize_json(
            data["glossaryTerms"]
        )
    if data.get("domainUnitId") is not None:
        out["domain_unit_id"] = data["domainUnitId"]
    if data.get("projectProfileId") is not None:
        out["project_profile_id"] = data["projectProfileId"]
    if data.get("userParameters") is not None:
        import capo_datazone.types.environment_configuration_user_parameters_list

        out["user_parameters"] = (
            capo_datazone.types.environment_configuration_user_parameters_list._deserialize_json(
                data["userParameters"]
            )
        )
    if data.get("environmentDeploymentDetails") is not None:
        import capo_datazone.types.environment_deployment_details

        out["environment_deployment_details"] = (
            capo_datazone.types.environment_deployment_details._deserialize_json(
                data["environmentDeploymentDetails"]
            )
        )
    if data.get("projectCategory") is not None:
        out["project_category"] = data["projectCategory"]
    return out


def _redact_sensitive(value: CreateProjectOutput) -> dict[str, Any]:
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
