"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#CreateDataAutomationProjectRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.client_token
    import capo_bedrock_data_automation.types.custom_output_configuration
    import capo_bedrock_data_automation.types.data_automation_library_configuration
    import capo_bedrock_data_automation.types.data_automation_project_description
    import capo_bedrock_data_automation.types.data_automation_project_name
    import capo_bedrock_data_automation.types.data_automation_project_stage
    import capo_bedrock_data_automation.types.data_automation_project_type
    import capo_bedrock_data_automation.types.encryption_configuration
    import capo_bedrock_data_automation.types.override_configuration
    import capo_bedrock_data_automation.types.standard_output_configuration
    import capo_bedrock_data_automation.types.tag_list


class CreateDataAutomationProjectRequest(TypedDict, closed=True):
    project_name: "capo_bedrock_data_automation.types.data_automation_project_name.DataAutomationProjectName"
    project_description: NotRequired[
        "capo_bedrock_data_automation.types.data_automation_project_description.DataAutomationProjectDescription"
    ]
    project_stage: NotRequired[
        "capo_bedrock_data_automation.types.data_automation_project_stage.DataAutomationProjectStage"
    ]
    project_type: NotRequired[
        "capo_bedrock_data_automation.types.data_automation_project_type.DataAutomationProjectType"
    ]
    standard_output_configuration: "capo_bedrock_data_automation.types.standard_output_configuration.StandardOutputConfiguration"
    custom_output_configuration: NotRequired[
        "capo_bedrock_data_automation.types.custom_output_configuration.CustomOutputConfiguration"
    ]
    override_configuration: NotRequired[
        "capo_bedrock_data_automation.types.override_configuration.OverrideConfiguration"
    ]
    data_automation_library_configuration: NotRequired[
        "capo_bedrock_data_automation.types.data_automation_library_configuration.DataAutomationLibraryConfiguration"
    ]
    client_token: NotRequired[
        "capo_bedrock_data_automation.types.client_token.ClientToken"
    ]
    encryption_configuration: NotRequired[
        "capo_bedrock_data_automation.types.encryption_configuration.EncryptionConfiguration"
    ]
    tags: NotRequired["capo_bedrock_data_automation.types.tag_list.TagList"]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDataAutomationProjectRequest) -> dict:
    out: dict = {}
    out["projectName"] = value["project_name"]
    if "project_description" in value:
        out["projectDescription"] = value["project_description"]
    if "project_stage" in value:
        import capo_bedrock_data_automation.types.data_automation_project_stage

        out["projectStage"] = (
            capo_bedrock_data_automation.types.data_automation_project_stage._serialize_json(
                value["project_stage"]
            )
        )
    if "project_type" in value:
        import capo_bedrock_data_automation.types.data_automation_project_type

        out["projectType"] = (
            capo_bedrock_data_automation.types.data_automation_project_type._serialize_json(
                value["project_type"]
            )
        )
    import capo_bedrock_data_automation.types.standard_output_configuration

    out["standardOutputConfiguration"] = (
        capo_bedrock_data_automation.types.standard_output_configuration._serialize_json(
            value["standard_output_configuration"]
        )
    )
    if "custom_output_configuration" in value:
        import capo_bedrock_data_automation.types.custom_output_configuration

        out["customOutputConfiguration"] = (
            capo_bedrock_data_automation.types.custom_output_configuration._serialize_json(
                value["custom_output_configuration"]
            )
        )
    if "override_configuration" in value:
        import capo_bedrock_data_automation.types.override_configuration

        out["overrideConfiguration"] = (
            capo_bedrock_data_automation.types.override_configuration._serialize_json(
                value["override_configuration"]
            )
        )
    if "data_automation_library_configuration" in value:
        import capo_bedrock_data_automation.types.data_automation_library_configuration

        out["dataAutomationLibraryConfiguration"] = (
            capo_bedrock_data_automation.types.data_automation_library_configuration._serialize_json(
                value["data_automation_library_configuration"]
            )
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "encryption_configuration" in value:
        import capo_bedrock_data_automation.types.encryption_configuration

        out["encryptionConfiguration"] = (
            capo_bedrock_data_automation.types.encryption_configuration._serialize_json(
                value["encryption_configuration"]
            )
        )
    if "tags" in value:
        import capo_bedrock_data_automation.types.tag_list

        out["tags"] = capo_bedrock_data_automation.types.tag_list._serialize_json(
            value["tags"]
        )
    return out


def _redact_sensitive(value: CreateDataAutomationProjectRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "project_name" in value:
        out["project_name"] = "*** Sensitive Data Redacted ***"
    if "project_description" in value:
        out["project_description"] = "*** Sensitive Data Redacted ***"
    return out
