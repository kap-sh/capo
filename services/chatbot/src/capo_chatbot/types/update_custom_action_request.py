"""Generated from Smithy shape ``com.amazonaws.chatbot#UpdateCustomActionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chatbot.types.custom_action_alias_name
    import capo_chatbot.types.custom_action_arn
    import capo_chatbot.types.custom_action_attachment_list
    import capo_chatbot.types.custom_action_definition


class UpdateCustomActionRequest(TypedDict, closed=True):
    custom_action_arn: "capo_chatbot.types.custom_action_arn.CustomActionArn"
    """<p>The fully defined Amazon Resource Name (ARN) of the custom action.</p>"""
    definition: "capo_chatbot.types.custom_action_definition.CustomActionDefinition"
    """<p>The definition of the command to run when invoked as an alias or as an action button.</p>"""
    alias_name: NotRequired[
        "capo_chatbot.types.custom_action_alias_name.CustomActionAliasName"
    ]
    """<p>The name used to invoke this action in the chat channel. For example, <code>@aws run my-alias</code>.</p>"""
    attachments: NotRequired[
        "capo_chatbot.types.custom_action_attachment_list.CustomActionAttachmentList"
    ]
    """<p>Defines when this custom action button should be attached to a notification.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateCustomActionRequest) -> dict:
    out: dict = {}
    out["CustomActionArn"] = value["custom_action_arn"]
    import capo_chatbot.types.custom_action_definition

    out["Definition"] = capo_chatbot.types.custom_action_definition._serialize_json(
        value["definition"]
    )
    if "alias_name" in value:
        out["AliasName"] = value["alias_name"]
    if "attachments" in value:
        import capo_chatbot.types.custom_action_attachment_list

        out["Attachments"] = (
            capo_chatbot.types.custom_action_attachment_list._serialize_json(
                value["attachments"]
            )
        )
    return out
