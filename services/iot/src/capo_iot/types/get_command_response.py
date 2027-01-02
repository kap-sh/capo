"""Generated from Smithy shape ``com.amazonaws.iot#GetCommandResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.boolean_wrapper_object
    import capo_iot.types.command_arn
    import capo_iot.types.command_description
    import capo_iot.types.command_id
    import capo_iot.types.command_namespace
    import capo_iot.types.command_parameter_list
    import capo_iot.types.command_payload
    import capo_iot.types.command_payload_template_string
    import capo_iot.types.command_preprocessor
    import capo_iot.types.date_type
    import capo_iot.types.deprecation_flag
    import capo_iot.types.display_name
    import capo_iot.types.role_arn


class GetCommandResponse(TypedDict, closed=True):
    command_id: NotRequired["capo_iot.types.command_id.CommandId"]
    """<p>The unique identifier of the command.</p>"""
    command_arn: NotRequired["capo_iot.types.command_arn.CommandArn"]
    """<p>The Amazon Resource Number (ARN) of the command. For example, <code>arn:aws:iot:<region>:<accountid>:command/<commandId></code> </p>"""
    namespace: NotRequired["capo_iot.types.command_namespace.CommandNamespace"]
    """<p>The namespace of the command.</p>"""
    display_name: NotRequired["capo_iot.types.display_name.DisplayName"]
    """<p>The user-friendly name in the console for the command.</p>"""
    description: NotRequired["capo_iot.types.command_description.CommandDescription"]
    """<p>A short text description of the command.</p>"""
    mandatory_parameters: NotRequired[
        "capo_iot.types.command_parameter_list.CommandParameterList"
    ]
    """<p>A list of parameters for the command created.</p>"""
    payload: NotRequired["capo_iot.types.command_payload.CommandPayload"]
    """<p>The payload object that you provided for the command.</p>"""
    payload_template: NotRequired[
        "capo_iot.types.command_payload_template_string.CommandPayloadTemplateString"
    ]
    """<p>The payload template for the dynamic command.</p>"""
    preprocessor: NotRequired["capo_iot.types.command_preprocessor.CommandPreprocessor"]
    """<p>Configuration that determines how <code>payloadTemplate</code> is processed to generate command execution payload.</p>"""
    role_arn: NotRequired["capo_iot.types.role_arn.RoleArn"]
    """<p>The IAM role that you provided when creating the command with <code>AWS-IoT-FleetWise</code> as the namespace.</p>"""
    created_at: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The timestamp, when the command was created.</p>"""
    last_updated_at: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The timestamp, when the command was last updated.</p>"""
    deprecated: NotRequired["capo_iot.types.deprecation_flag.DeprecationFlag"]
    """<p>Indicates whether the command has been deprecated.</p>"""
    pending_deletion: NotRequired[
        "capo_iot.types.boolean_wrapper_object.BooleanWrapperObject"
    ]
    """<p>Indicates whether the command is being deleted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCommandResponse:
    out: GetCommandResponse = {}  # type: ignore[typeddict-item]
    if data.get("commandId") is not None:
        out["command_id"] = data["commandId"]
    if data.get("commandArn") is not None:
        out["command_arn"] = data["commandArn"]
    if data.get("namespace") is not None:
        import capo_iot.types.command_namespace

        out["namespace"] = capo_iot.types.command_namespace._deserialize_json(
            data["namespace"]
        )
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("mandatoryParameters") is not None:
        import capo_iot.types.command_parameter_list

        out["mandatory_parameters"] = (
            capo_iot.types.command_parameter_list._deserialize_json(
                data["mandatoryParameters"]
            )
        )
    if data.get("payload") is not None:
        import capo_iot.types.command_payload

        out["payload"] = capo_iot.types.command_payload._deserialize_json(
            data["payload"]
        )
    if data.get("payloadTemplate") is not None:
        out["payload_template"] = data["payloadTemplate"]
    if data.get("preprocessor") is not None:
        import capo_iot.types.command_preprocessor

        out["preprocessor"] = capo_iot.types.command_preprocessor._deserialize_json(
            data["preprocessor"]
        )
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("createdAt") is not None:
        import capo_iot.types.date_type

        out["created_at"] = capo_iot.types.date_type._deserialize_json(
            data["createdAt"]
        )
    if data.get("lastUpdatedAt") is not None:
        import capo_iot.types.date_type

        out["last_updated_at"] = capo_iot.types.date_type._deserialize_json(
            data["lastUpdatedAt"]
        )
    if data.get("deprecated") is not None:
        out["deprecated"] = data["deprecated"]
    if data.get("pendingDeletion") is not None:
        out["pending_deletion"] = data["pendingDeletion"]
    return out
