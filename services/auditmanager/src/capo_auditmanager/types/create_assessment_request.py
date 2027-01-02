"""Generated from Smithy shape ``com.amazonaws.auditmanager#CreateAssessmentRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.assessment_description
    import capo_auditmanager.types.assessment_name
    import capo_auditmanager.types.assessment_reports_destination
    import capo_auditmanager.types.roles
    import capo_auditmanager.types.scope
    import capo_auditmanager.types.tag_map
    import capo_auditmanager.types.uuid


class CreateAssessmentRequest(TypedDict, closed=True):
    name: "capo_auditmanager.types.assessment_name.AssessmentName"
    """<p> The name of the assessment to be created. </p>"""
    description: NotRequired[
        "capo_auditmanager.types.assessment_description.AssessmentDescription"
    ]
    """<p> The optional description of the assessment to be created. </p>"""
    assessment_reports_destination: "capo_auditmanager.types.assessment_reports_destination.AssessmentReportsDestination"
    """<p> The assessment report storage destination for the assessment that's being created. </p>"""
    scope: "capo_auditmanager.types.scope.Scope"
    roles: "capo_auditmanager.types.roles.Roles"
    """<p> The list of roles for the assessment. </p>"""
    framework_id: "capo_auditmanager.types.uuid.UUID"
    """<p> The identifier for the framework that the assessment will be created from. </p>"""
    tags: NotRequired["capo_auditmanager.types.tag_map.TagMap"]
    """<p> The tags that are associated with the assessment. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateAssessmentRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_auditmanager.types.assessment_reports_destination

    out["assessmentReportsDestination"] = (
        capo_auditmanager.types.assessment_reports_destination._serialize_json(
            value["assessment_reports_destination"]
        )
    )
    import capo_auditmanager.types.scope

    out["scope"] = capo_auditmanager.types.scope._serialize_json(value["scope"])
    import capo_auditmanager.types.roles

    out["roles"] = capo_auditmanager.types.roles._serialize_json(value["roles"])
    out["frameworkId"] = value["framework_id"]
    if "tags" in value:
        import capo_auditmanager.types.tag_map

        out["tags"] = capo_auditmanager.types.tag_map._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: CreateAssessmentRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "assessment_reports_destination" in value:
        out["assessment_reports_destination"] = "*** Sensitive Data Redacted ***"
    if "scope" in value:
        out["scope"] = "*** Sensitive Data Redacted ***"
    if "roles" in value:
        out["roles"] = "*** Sensitive Data Redacted ***"
    return out
