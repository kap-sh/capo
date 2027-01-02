"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#UpdateTestRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.iam_role_name
    import capo_resiliencehubv2.types.logging_configuration
    import capo_resiliencehubv2.types.stop_condition_list
    import capo_resiliencehubv2.types.test_id
    import capo_resiliencehubv2.types.test_parameters
    import capo_resiliencehubv2.types.test_template_version_id


class UpdateTestRequest(TypedDict, closed=True):
    test_id: "capo_resiliencehubv2.types.test_id.TestId"
    """<p>The identifier of the test to update.</p>"""
    service_arn: "capo_resiliencehubv2.types.arn.Arn"
    """<p>The ARN of the service the test belongs to.</p>"""
    logging_configuration: NotRequired[
        "capo_resiliencehubv2.types.logging_configuration.LoggingConfiguration"
    ]
    """<p>The updated logging configuration for the test.</p>"""
    stop_conditions: NotRequired[
        "capo_resiliencehubv2.types.stop_condition_list.StopConditionList"
    ]
    """<p>The updated stop conditions for the test.</p>"""
    role_name: NotRequired["capo_resiliencehubv2.types.iam_role_name.IamRoleName"]
    """<p>The updated IAM execution role name.</p>"""
    parameters: NotRequired["capo_resiliencehubv2.types.test_parameters.TestParameters"]
    """<p>The updated parameter values for the test.</p>"""
    test_template_version: NotRequired[
        "capo_resiliencehubv2.types.test_template_version_id.TestTemplateVersionId"
    ]
    """<p>The version of the custom test template to pin the test to. The test takes the actions, evaluation criteria, and duration of that version. Member accounts can use only the latest version of a shared test template. You can't change the version of a test that you created from a recommended test template.</p> <p>AWS Resilience Hub checks the test boundary and RTO again for the new version. If the version can't be used, the operation fails with the message <code>Version N can't be used for this test</code>, followed by the reason.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateTestRequest) -> dict:
    out: dict = {}
    out["testId"] = value["test_id"]
    out["serviceArn"] = value["service_arn"]
    if "logging_configuration" in value:
        import capo_resiliencehubv2.types.logging_configuration

        out["loggingConfiguration"] = (
            capo_resiliencehubv2.types.logging_configuration._serialize_json(
                value["logging_configuration"]
            )
        )
    if "stop_conditions" in value:
        import capo_resiliencehubv2.types.stop_condition_list

        out["stopConditions"] = (
            capo_resiliencehubv2.types.stop_condition_list._serialize_json(
                value["stop_conditions"]
            )
        )
    if "role_name" in value:
        out["roleName"] = value["role_name"]
    if "parameters" in value:
        import capo_resiliencehubv2.types.test_parameters

        out["parameters"] = capo_resiliencehubv2.types.test_parameters._serialize_json(
            value["parameters"]
        )
    if "test_template_version" in value:
        out["testTemplateVersion"] = value["test_template_version"]
    return out
