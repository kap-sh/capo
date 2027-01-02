"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#CreateBlueprintRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.blueprint_name
    import capo_bedrock_data_automation.types.blueprint_schema
    import capo_bedrock_data_automation.types.blueprint_stage
    import capo_bedrock_data_automation.types.client_token
    import capo_bedrock_data_automation.types.encryption_configuration
    import capo_bedrock_data_automation.types.tag_list
    import capo_bedrock_data_automation.types.type


class CreateBlueprintRequest(TypedDict, closed=True):
    blueprint_name: "capo_bedrock_data_automation.types.blueprint_name.BlueprintName"
    type: "capo_bedrock_data_automation.types.type.Type"
    blueprint_stage: NotRequired[
        "capo_bedrock_data_automation.types.blueprint_stage.BlueprintStage"
    ]
    schema: "capo_bedrock_data_automation.types.blueprint_schema.BlueprintSchema"
    client_token: NotRequired[
        "capo_bedrock_data_automation.types.client_token.ClientToken"
    ]
    encryption_configuration: NotRequired[
        "capo_bedrock_data_automation.types.encryption_configuration.EncryptionConfiguration"
    ]
    tags: NotRequired["capo_bedrock_data_automation.types.tag_list.TagList"]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateBlueprintRequest) -> dict:
    out: dict = {}
    out["blueprintName"] = value["blueprint_name"]
    import capo_bedrock_data_automation.types.type

    out["type"] = capo_bedrock_data_automation.types.type._serialize_json(value["type"])
    if "blueprint_stage" in value:
        import capo_bedrock_data_automation.types.blueprint_stage

        out["blueprintStage"] = (
            capo_bedrock_data_automation.types.blueprint_stage._serialize_json(
                value["blueprint_stage"]
            )
        )
    out["schema"] = value["schema"]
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


def _redact_sensitive(value: CreateBlueprintRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "blueprint_name" in value:
        out["blueprint_name"] = "*** Sensitive Data Redacted ***"
    if "schema" in value:
        out["schema"] = "*** Sensitive Data Redacted ***"
    return out
