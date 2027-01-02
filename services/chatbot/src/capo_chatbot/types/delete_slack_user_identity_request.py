"""Generated from Smithy shape ``com.amazonaws.chatbot#DeleteSlackUserIdentityRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chatbot.types.chat_configuration_arn
    import capo_chatbot.types.slack_team_id
    import capo_chatbot.types.slack_user_id


class DeleteSlackUserIdentityRequest(TypedDict, closed=True):
    chat_configuration_arn: (
        "capo_chatbot.types.chat_configuration_arn.ChatConfigurationArn"
    )
    """<p>The ARN of the SlackChannelConfiguration associated with the user identity to delete.</p>"""
    slack_team_id: "capo_chatbot.types.slack_team_id.SlackTeamId"
    """<p>The ID of the Slack workspace authorized with AWS Chatbot.</p>"""
    slack_user_id: "capo_chatbot.types.slack_user_id.SlackUserId"
    """<p>The ID of the user in Slack</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteSlackUserIdentityRequest) -> dict:
    out: dict = {}
    out["ChatConfigurationArn"] = value["chat_configuration_arn"]
    out["SlackTeamId"] = value["slack_team_id"]
    out["SlackUserId"] = value["slack_user_id"]
    return out
