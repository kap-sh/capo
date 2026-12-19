"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#CreateTestTemplateRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.client_token
    import capo_resiliencehubv2.types.entity_description
    import capo_resiliencehubv2.types.entity_name
    import capo_resiliencehubv2.types.tag_map
    import capo_resiliencehubv2.types.test_template_action_inputs_list
    import capo_resiliencehubv2.types.test_template_evaluation_criteria
    import capo_resiliencehubv2.types.test_template_test_boundary


class CreateTestTemplateRequest(TypedDict, closed=True):
    name: "capo_resiliencehubv2.types.entity_name.EntityName"
    """<p>The name of the test template. The name must meet the following requirements:</p> <ul> <li> <p>Contains 2-60 letters, numbers, hyphens, or underscores, and starts with a letter or number.</p> </li> <li> <p>Doesn't start with <code>aws</code>, in any combination of uppercase and lowercase letters.</p> </li> <li> <p>Is unique among the test templates in your account and Region.</p> </li> </ul> <p>You can't change the name after you create the template.</p>"""
    description: "capo_resiliencehubv2.types.entity_description.EntityDescription"
    """<p>A description of the test template. You must provide a description, and it can't be blank.</p>"""
    test_boundary: "capo_resiliencehubv2.types.test_template_test_boundary.TestTemplateTestBoundary"
    """<p>The scope of the disruption that the test template simulates. You can't change the test boundary after you create the template.</p>"""
    evaluation_criteria: "capo_resiliencehubv2.types.test_template_evaluation_criteria.TestTemplateEvaluationCriteria"
    """<p>How AWS Resilience Hub evaluates the runs of tests that you create from this template.</p>"""
    actions: "capo_resiliencehubv2.types.test_template_action_inputs_list.TestTemplateActionInputsList"
    """<p>The fault actions that the test template runs. A template can have up to 10 actions, including wait actions.</p>"""
    tags: NotRequired["capo_resiliencehubv2.types.tag_map.TagMap"]
    """<p>The tags to add to the test template.</p>"""
    sharing_enabled: NotRequired["bool"]
    """<p>Specifies whether you share the test template with your organization. To enable sharing, you must be the delegated administrator or the management account of your organization. The default is false.</p>"""
    client_token: NotRequired["capo_resiliencehubv2.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If this token matches a previous request, AWS Resilience Hub ignores the request, but doesn't return an error, and returns the test template that the first request created.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateTestTemplateRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["description"] = value["description"]
    import capo_resiliencehubv2.types.test_template_test_boundary

    out["testBoundary"] = (
        capo_resiliencehubv2.types.test_template_test_boundary.serialize_json(
            value["test_boundary"]
        )
    )
    import capo_resiliencehubv2.types.test_template_evaluation_criteria

    out["evaluationCriteria"] = (
        capo_resiliencehubv2.types.test_template_evaluation_criteria.serialize_json(
            value["evaluation_criteria"]
        )
    )
    import capo_resiliencehubv2.types.test_template_action_inputs_list

    out["actions"] = (
        capo_resiliencehubv2.types.test_template_action_inputs_list.serialize_json(
            value["actions"]
        )
    )
    if "tags" in value:
        import capo_resiliencehubv2.types.tag_map

        out["tags"] = capo_resiliencehubv2.types.tag_map.serialize_json(value["tags"])
    if "sharing_enabled" in value:
        out["sharingEnabled"] = value["sharing_enabled"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> CreateTestTemplateRequest:
    out: CreateTestTemplateRequest = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    else:
        out["description"] = ""
    if data.get("testBoundary") is not None:
        import capo_resiliencehubv2.types.test_template_test_boundary

        out["test_boundary"] = (
            capo_resiliencehubv2.types.test_template_test_boundary.deserialize_json(
                data["testBoundary"]
            )
        )
    else:
        import typing

        out["test_boundary"] = typing.cast(
            "capo_resiliencehubv2.types.test_template_test_boundary.TestTemplateTestBoundary",
            "",
        )
    if data.get("evaluationCriteria") is not None:
        import capo_resiliencehubv2.types.test_template_evaluation_criteria

        out["evaluation_criteria"] = (
            capo_resiliencehubv2.types.test_template_evaluation_criteria.deserialize_json(
                data["evaluationCriteria"]
            )
        )
    else:
        import typing

        out["evaluation_criteria"] = typing.cast(
            "capo_resiliencehubv2.types.test_template_evaluation_criteria.TestTemplateEvaluationCriteria",
            "",
        )
    if data.get("actions") is not None:
        import capo_resiliencehubv2.types.test_template_action_inputs_list

        out["actions"] = (
            capo_resiliencehubv2.types.test_template_action_inputs_list.deserialize_json(
                data["actions"]
            )
        )
    else:
        out["actions"] = []
    if data.get("tags") is not None:
        import capo_resiliencehubv2.types.tag_map

        out["tags"] = capo_resiliencehubv2.types.tag_map.deserialize_json(data["tags"])
    if data.get("sharingEnabled") is not None:
        out["sharing_enabled"] = data["sharingEnabled"]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out


def redact_sensitive(value: CreateTestTemplateRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        out["tags"] = "*** Sensitive Data Redacted ***"
    return out
