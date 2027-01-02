"""Generated from Smithy shape ``com.amazonaws.connect#StartAssistantContactRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.ai_agent_input
    import capo_connect.types.attributes
    import capo_connect.types.chat_message
    import capo_connect.types.client_token
    import capo_connect.types.contact_id
    import capo_connect.types.instance_id
    import capo_connect.types.participant_details
    import capo_connect.types.persistent_chat


class StartAssistantContactRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    ai_agent: "capo_connect.types.ai_agent_input.AiAgentInput"
    """<p>The AI agent configuration for this contact.</p>"""
    participant_details: "capo_connect.types.participant_details.ParticipantDetails"
    """<p>The display name and other details that identify the chat participant.</p>"""
    initial_message: NotRequired["capo_connect.types.chat_message.ChatMessage"]
    """<p>The initial message to send to the newly created chat.</p>"""
    attributes: NotRequired["capo_connect.types.attributes.Attributes"]
    """<p>A map of key-value pairs to associate with the contact. We make these attributes available to flows as standard contact attributes.</p> <p>You can provide up to 32,768 UTF-8 bytes across all key-value pairs for each contact.</p>"""
    client_token: NotRequired["capo_connect.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided, the Amazon Web Services SDK populates this field. For more information about idempotency, see <a href="https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/">Making retries safe with idempotent APIs</a>.</p>"""
    persistent_chat: NotRequired["capo_connect.types.persistent_chat.PersistentChat"]
    """<p>The configuration that enables persistent chat. For more information about persistent chat and its use cases, see <a href="https://docs.aws.amazon.com/connect/latest/adminguide/chat-persistence.html">Enable persistent chat</a>.</p>"""
    related_contact_id: NotRequired["capo_connect.types.contact_id.ContactId"]
    """<p>The identifier of a Connect Customer contact related to the new assistant contact.</p> <note> <p>You cannot provide both <code>RelatedContactId</code> and <code>PersistentChat</code>.</p> </note>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartAssistantContactRequest) -> dict:
    out: dict = {}
    out["InstanceId"] = value["instance_id"]
    import capo_connect.types.ai_agent_input

    out["AiAgent"] = capo_connect.types.ai_agent_input._serialize_json(
        value["ai_agent"]
    )
    import capo_connect.types.participant_details

    out["ParticipantDetails"] = capo_connect.types.participant_details._serialize_json(
        value["participant_details"]
    )
    if "initial_message" in value:
        import capo_connect.types.chat_message

        out["InitialMessage"] = capo_connect.types.chat_message._serialize_json(
            value["initial_message"]
        )
    if "attributes" in value:
        import capo_connect.types.attributes

        out["Attributes"] = capo_connect.types.attributes._serialize_json(
            value["attributes"]
        )
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "persistent_chat" in value:
        import capo_connect.types.persistent_chat

        out["PersistentChat"] = capo_connect.types.persistent_chat._serialize_json(
            value["persistent_chat"]
        )
    if "related_contact_id" in value:
        out["RelatedContactId"] = value["related_contact_id"]
    return out
