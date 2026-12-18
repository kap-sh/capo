"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#ListMigrationWorkflowsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.application_configuration_name
    import capo_migrationhuborchestrator.types.max_results
    import capo_migrationhuborchestrator.types.migration_workflow_status_enum
    import capo_migrationhuborchestrator.types.next_token
    import capo_migrationhuborchestrator.types.template_id


class ListMigrationWorkflowsRequest(TypedDict, closed=True):
    max_results: "capo_migrationhuborchestrator.types.max_results.MaxResults"
    """<p>The maximum number of results that can be returned.</p>"""
    next_token: NotRequired["capo_migrationhuborchestrator.types.next_token.NextToken"]
    """<p>The pagination token.</p>"""
    template_id: NotRequired[
        "capo_migrationhuborchestrator.types.template_id.TemplateId"
    ]
    """<p>The ID of the template.</p>"""
    ads_application_configuration_name: NotRequired[
        "capo_migrationhuborchestrator.types.application_configuration_name.ApplicationConfigurationName"
    ]
    """<p>The name of the application configured in Application Discovery Service.</p>"""
    status: NotRequired[
        "capo_migrationhuborchestrator.types.migration_workflow_status_enum.MigrationWorkflowStatusEnum"
    ]
    """<p>The status of the migration workflow.</p>"""
    name: NotRequired["str"]
    """<p>The name of the migration workflow.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListMigrationWorkflowsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListMigrationWorkflowsRequest:
    out: ListMigrationWorkflowsRequest = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    else:
        out["max_results"] = 0
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("templateId") is not None:
        out["template_id"] = data["templateId"]
    if data.get("adsApplicationConfigurationName") is not None:
        out["ads_application_configuration_name"] = data[
            "adsApplicationConfigurationName"
        ]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
