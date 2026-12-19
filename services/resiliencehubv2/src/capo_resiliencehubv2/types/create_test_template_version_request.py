"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#CreateTestTemplateVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.client_token
    import capo_resiliencehubv2.types.entity_description
    import capo_resiliencehubv2.types.service_owned_arn
    import capo_resiliencehubv2.types.test_template_action_inputs_list
    import capo_resiliencehubv2.types.test_template_evaluation_criteria


class CreateTestTemplateVersionRequest(TypedDict, closed=True):
    test_template_arn: "capo_resiliencehubv2.types.service_owned_arn.ServiceOwnedArn"
    """<p>The ARN of the test template to create a version of.</p>"""
    evaluation_criteria: NotRequired[
        "capo_resiliencehubv2.types.test_template_evaluation_criteria.TestTemplateEvaluationCriteria"
    ]
    """<p>How AWS Resilience Hub evaluates the runs of tests that use this version.</p>"""
    actions: NotRequired[
        "capo_resiliencehubv2.types.test_template_action_inputs_list.TestTemplateActionInputsList"
    ]
    """<p>The fault actions for the new version. When specified, this list replaces all of the actions of the previous version.</p>"""
    version_description: NotRequired[
        "capo_resiliencehubv2.types.entity_description.EntityDescription"
    ]
    """<p>A description of the changes in this version.</p>"""
    client_token: NotRequired["capo_resiliencehubv2.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If this token matches a previous request, AWS Resilience Hub ignores the request, but doesn't return an error.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateTestTemplateVersionRequest) -> dict:
    out: dict = {}
    out["testTemplateArn"] = value["test_template_arn"]
    if "evaluation_criteria" in value:
        import capo_resiliencehubv2.types.test_template_evaluation_criteria

        out["evaluationCriteria"] = (
            capo_resiliencehubv2.types.test_template_evaluation_criteria.serialize_json(
                value["evaluation_criteria"]
            )
        )
    if "actions" in value:
        import capo_resiliencehubv2.types.test_template_action_inputs_list

        out["actions"] = (
            capo_resiliencehubv2.types.test_template_action_inputs_list.serialize_json(
                value["actions"]
            )
        )
    if "version_description" in value:
        out["versionDescription"] = value["version_description"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> CreateTestTemplateVersionRequest:
    out: CreateTestTemplateVersionRequest = {}  # type: ignore[typeddict-item]
    if data.get("testTemplateArn") is not None:
        out["test_template_arn"] = data["testTemplateArn"]
    else:
        out["test_template_arn"] = ""
    if data.get("evaluationCriteria") is not None:
        import capo_resiliencehubv2.types.test_template_evaluation_criteria

        out["evaluation_criteria"] = (
            capo_resiliencehubv2.types.test_template_evaluation_criteria.deserialize_json(
                data["evaluationCriteria"]
            )
        )
    if data.get("actions") is not None:
        import capo_resiliencehubv2.types.test_template_action_inputs_list

        out["actions"] = (
            capo_resiliencehubv2.types.test_template_action_inputs_list.deserialize_json(
                data["actions"]
            )
        )
    if data.get("versionDescription") is not None:
        out["version_description"] = data["versionDescription"]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
