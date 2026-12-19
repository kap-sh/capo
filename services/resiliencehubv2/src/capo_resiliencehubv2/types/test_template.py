"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestTemplate``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_resiliencehubv2.types.organization_id
    import capo_resiliencehubv2.types.service_owned_arn
    import capo_resiliencehubv2.types.tag_map
    import capo_resiliencehubv2.types.test_action_list
    import capo_resiliencehubv2.types.test_template_evaluation_criteria
    import capo_resiliencehubv2.types.test_template_parameter_list
    import capo_resiliencehubv2.types.test_template_test_boundary
    import capo_resiliencehubv2.types.test_template_version_id


class TestTemplate(TypedDict, closed=True):
    test_template_arn: "capo_resiliencehubv2.types.service_owned_arn.ServiceOwnedArn"
    """<p>The ARN of the test template.</p>"""
    name: "str"
    """<p>The name of the test template.</p>"""
    test_boundary: NotRequired[
        "capo_resiliencehubv2.types.test_template_test_boundary.TestTemplateTestBoundary"
    ]
    """<p>The scope of the disruption that the test template simulates.</p>"""
    evaluation_criteria: NotRequired[
        "capo_resiliencehubv2.types.test_template_evaluation_criteria.TestTemplateEvaluationCriteria"
    ]
    """<p>How AWS Resilience Hub evaluates the runs of tests that you create from this test template.</p>"""
    description: NotRequired["str"]
    """<p>A description of the test template.</p>"""
    version_description: NotRequired["str"]
    """<p>The description of the changes in this version. Absent when the version has no description.</p>"""
    parameters: NotRequired[
        "capo_resiliencehubv2.types.test_template_parameter_list.TestTemplateParameterList"
    ]
    """<p>The parameters the test template accepts.</p>"""
    actions: NotRequired["capo_resiliencehubv2.types.test_action_list.TestActionList"]
    """<p>The fault actions the test template runs.</p>"""
    max_duration_in_minutes: NotRequired["int"]
    """<p>The maximum duration of a test run, in minutes, calculated from the longest chain of actions in the test template. Present for custom test templates only.</p>"""
    version: NotRequired[
        "capo_resiliencehubv2.types.test_template_version_id.TestTemplateVersionId"
    ]
    """<p>The version of the test template. Recommended test templates have a single version, 1.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The date and time that the test template was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time that the description or organization sharing of the test template was last updated.</p>"""
    version_created_at: NotRequired["datetime.datetime"]
    """<p>The date and time that this version was created. Absent for version 1. For version 1, see <code>createdAt</code>.</p>"""
    tags: NotRequired["capo_resiliencehubv2.types.tag_map.TagMap"]
    """<p>The tags on the test template. Recommended test templates don't have tags.</p>"""
    sharing_enabled: NotRequired["bool"]
    """<p>Specifies whether the owner shares the test template with their organization. Returned only to the account that owns the template.</p>"""
    organization_id: NotRequired[
        "capo_resiliencehubv2.types.organization_id.OrganizationId"
    ]
    """<p>The identifier of the organization that the test template is shared with. Present only while sharing is enabled.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TestTemplate) -> dict:
    out: dict = {}
    out["testTemplateArn"] = value["test_template_arn"]
    out["name"] = value["name"]
    if "test_boundary" in value:
        import capo_resiliencehubv2.types.test_template_test_boundary

        out["testBoundary"] = (
            capo_resiliencehubv2.types.test_template_test_boundary.serialize_json(
                value["test_boundary"]
            )
        )
    if "evaluation_criteria" in value:
        import capo_resiliencehubv2.types.test_template_evaluation_criteria

        out["evaluationCriteria"] = (
            capo_resiliencehubv2.types.test_template_evaluation_criteria.serialize_json(
                value["evaluation_criteria"]
            )
        )
    if "description" in value:
        out["description"] = value["description"]
    if "version_description" in value:
        out["versionDescription"] = value["version_description"]
    if "parameters" in value:
        import capo_resiliencehubv2.types.test_template_parameter_list

        out["parameters"] = (
            capo_resiliencehubv2.types.test_template_parameter_list.serialize_json(
                value["parameters"]
            )
        )
    if "actions" in value:
        import capo_resiliencehubv2.types.test_action_list

        out["actions"] = capo_resiliencehubv2.types.test_action_list.serialize_json(
            value["actions"]
        )
    if "max_duration_in_minutes" in value:
        out["maxDurationInMinutes"] = value["max_duration_in_minutes"]
    if "version" in value:
        out["version"] = value["version"]
    if "created_at" in value:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["createdAt"] = capo_resiliencehubv2.types._prelude.timestamp.serialize_json(
            value["created_at"]
        )
    if "updated_at" in value:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["updatedAt"] = capo_resiliencehubv2.types._prelude.timestamp.serialize_json(
            value["updated_at"]
        )
    if "version_created_at" in value:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["versionCreatedAt"] = (
            capo_resiliencehubv2.types._prelude.timestamp.serialize_json(
                value["version_created_at"]
            )
        )
    if "tags" in value:
        import capo_resiliencehubv2.types.tag_map

        out["tags"] = capo_resiliencehubv2.types.tag_map.serialize_json(value["tags"])
    if "sharing_enabled" in value:
        out["sharingEnabled"] = value["sharing_enabled"]
    if "organization_id" in value:
        out["organizationId"] = value["organization_id"]
    return out


def deserialize_json(data: dict) -> TestTemplate:
    out: TestTemplate = {}  # type: ignore[typeddict-item]
    if data.get("testTemplateArn") is not None:
        out["test_template_arn"] = data["testTemplateArn"]
    else:
        out["test_template_arn"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("testBoundary") is not None:
        import capo_resiliencehubv2.types.test_template_test_boundary

        out["test_boundary"] = (
            capo_resiliencehubv2.types.test_template_test_boundary.deserialize_json(
                data["testBoundary"]
            )
        )
    if data.get("evaluationCriteria") is not None:
        import capo_resiliencehubv2.types.test_template_evaluation_criteria

        out["evaluation_criteria"] = (
            capo_resiliencehubv2.types.test_template_evaluation_criteria.deserialize_json(
                data["evaluationCriteria"]
            )
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("versionDescription") is not None:
        out["version_description"] = data["versionDescription"]
    if data.get("parameters") is not None:
        import capo_resiliencehubv2.types.test_template_parameter_list

        out["parameters"] = (
            capo_resiliencehubv2.types.test_template_parameter_list.deserialize_json(
                data["parameters"]
            )
        )
    if data.get("actions") is not None:
        import capo_resiliencehubv2.types.test_action_list

        out["actions"] = capo_resiliencehubv2.types.test_action_list.deserialize_json(
            data["actions"]
        )
    if data.get("maxDurationInMinutes") is not None:
        out["max_duration_in_minutes"] = data["maxDurationInMinutes"]
    if data.get("version") is not None:
        out["version"] = data["version"]
    if data.get("createdAt") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["created_at"] = (
            capo_resiliencehubv2.types._prelude.timestamp.deserialize_json(
                data["createdAt"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["updated_at"] = (
            capo_resiliencehubv2.types._prelude.timestamp.deserialize_json(
                data["updatedAt"]
            )
        )
    if data.get("versionCreatedAt") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["version_created_at"] = (
            capo_resiliencehubv2.types._prelude.timestamp.deserialize_json(
                data["versionCreatedAt"]
            )
        )
    if data.get("tags") is not None:
        import capo_resiliencehubv2.types.tag_map

        out["tags"] = capo_resiliencehubv2.types.tag_map.deserialize_json(data["tags"])
    if data.get("sharingEnabled") is not None:
        out["sharing_enabled"] = data["sharingEnabled"]
    if data.get("organizationId") is not None:
        out["organization_id"] = data["organizationId"]
    return out


def redact_sensitive(value: TestTemplate) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        out["tags"] = "*** Sensitive Data Redacted ***"
    return out
