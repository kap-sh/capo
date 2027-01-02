"""Generated from Smithy shape ``com.amazonaws.connect#UpdateContactRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.agent_contact_handling_config
    import capo_connect.types.contact_id
    import capo_connect.types.contact_references
    import capo_connect.types.description
    import capo_connect.types.endpoint
    import capo_connect.types.instance_id
    import capo_connect.types.name
    import capo_connect.types.nullable_additional_recipients
    import capo_connect.types.queue_info_input
    import capo_connect.types.segment_attributes
    import capo_connect.types.user_info


class UpdateContactRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    contact_id: "capo_connect.types.contact_id.ContactId"
    """<p>The identifier of the contact. This is the identifier of the contact associated with the first interaction with your contact center.</p>"""
    name: NotRequired["capo_connect.types.name.Name"]
    """<p>The name of the contact.</p>"""
    description: NotRequired["capo_connect.types.description.Description"]
    """<p>The description of the contact.</p>"""
    references: NotRequired["capo_connect.types.contact_references.ContactReferences"]
    """<p>Well-formed data on contact, shown to agents on Contact Control Panel (CCP).</p>"""
    segment_attributes: NotRequired[
        "capo_connect.types.segment_attributes.SegmentAttributes"
    ]
    """<p>A set of system defined key-value pairs stored on individual contact segments (unique contact ID) using an attribute map. The attributes are standard Connect Customer attributes. They can be accessed in flows.</p> <p>Attribute keys can include only alphanumeric, -, and _.</p> <p>This field can be used to show channel subtype, such as <code>connect:Guide</code>.</p> <p>Contact Expiry, and user-defined attributes (String - String) that are defined in predefined attributes, can be updated by using the UpdateContact API.</p>"""
    queue_info: NotRequired["capo_connect.types.queue_info_input.QueueInfoInput"]
    """<p> Information about the queue associated with a contact. This parameter can only be updated for external audio contacts. It is used when you integrate third-party systems with Contact Lens for analytics. For more information, see <a href="https://docs.aws.amazon.com/connect/latest/adminguide/contact-lens-integration.html">Connect Customer Contact Lens integration</a> in the <i> Connect Customer Administrator Guide</i>.</p>"""
    user_info: NotRequired["capo_connect.types.user_info.UserInfo"]
    """<p>Information about the agent associated with a contact. This parameter can only be updated for external audio contacts. It is used when you integrate third-party systems with Contact Lens for analytics. For more information, see <a href="https://docs.aws.amazon.com/connect/latest/adminguide/contact-lens-integration.html">Connect Customer Contact Lens integration</a> in the <i> Connect Customer Administrator Guide</i>.</p>"""
    customer_endpoint: NotRequired["capo_connect.types.endpoint.Endpoint"]
    """<p>The endpoint of the customer for which the contact was initiated. For external audio contacts, this is usually the end customer's phone number. This value can only be updated for external audio contacts. For more information, see <a href="https://docs.aws.amazon.com/connect/latest/adminguide/contact-lens-integration.html">Connect Customer Contact Lens integration</a> in the <i>Connect Customer Administrator Guide</i>. For email contacts with an <code>OUTBOUND</code> or <code>AGENT_REPLY</code> initiation method, this value can be updated while the outbound email is still a draft, before you send it.</p>"""
    system_endpoint: NotRequired["capo_connect.types.endpoint.Endpoint"]
    """<p>External system endpoint for the contact was initiated. For external audio contacts, this is the phone number of the external system such as the contact center. This value can only be updated for external audio contacts. For more information, see <a href="https://docs.aws.amazon.com/connect/latest/adminguide/contact-lens-integration.html">Connect Customer Contact Lens integration</a> in the <i>Connect Customer Administrator Guide</i>. For email contacts with an <code>OUTBOUND</code> or <code>AGENT_REPLY</code> initiation method, this value can be updated while the outbound email is still a draft, before you send it.</p>"""
    additional_recipients: NotRequired[
        "capo_connect.types.nullable_additional_recipients.NullableAdditionalRecipients"
    ]
    """<p>The additional recipients of an outbound email. Use this field to update the CC email address recipients of a contact. An empty list clears the existing CC recipients.</p>"""
    agent_contact_handling_config: NotRequired[
        "capo_connect.types.agent_contact_handling_config.AgentContactHandlingConfig"
    ]
    """<p>Information about how after contact work (ACW) is handled for the contact. Use this parameter to enable or disable ACW for a contact that the agent is handling.</p> <p>The ACW mode of the agent must be <code>ON_DEMAND</code> for the channel of the contact. This parameter cannot be updated for external audio contacts.</p> <p>When you include this parameter, you cannot include <code>Name</code>, <code>Description</code>, <code>References</code>, or <code>SegmentAttributes</code> in the same request.</p> <p>Only the Connect Customer agent workspace and Contact Control Panel (CCP) can set this parameter. They call <code>UpdateContact</code> through the Connect Customer service-linked role. If you include this parameter in a request made with other credentials, the request fails with <code>InvalidRequestException</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateContactRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "references" in value:
        import capo_connect.types.contact_references

        out["References"] = capo_connect.types.contact_references._serialize_json(
            value["references"]
        )
    if "segment_attributes" in value:
        import capo_connect.types.segment_attributes

        out["SegmentAttributes"] = (
            capo_connect.types.segment_attributes._serialize_json(
                value["segment_attributes"]
            )
        )
    if "queue_info" in value:
        import capo_connect.types.queue_info_input

        out["QueueInfo"] = capo_connect.types.queue_info_input._serialize_json(
            value["queue_info"]
        )
    if "user_info" in value:
        import capo_connect.types.user_info

        out["UserInfo"] = capo_connect.types.user_info._serialize_json(
            value["user_info"]
        )
    if "customer_endpoint" in value:
        import capo_connect.types.endpoint

        out["CustomerEndpoint"] = capo_connect.types.endpoint._serialize_json(
            value["customer_endpoint"]
        )
    if "system_endpoint" in value:
        import capo_connect.types.endpoint

        out["SystemEndpoint"] = capo_connect.types.endpoint._serialize_json(
            value["system_endpoint"]
        )
    if "additional_recipients" in value:
        import capo_connect.types.nullable_additional_recipients

        out["AdditionalRecipients"] = (
            capo_connect.types.nullable_additional_recipients._serialize_json(
                value["additional_recipients"]
            )
        )
    if "agent_contact_handling_config" in value:
        import capo_connect.types.agent_contact_handling_config

        out["AgentContactHandlingConfig"] = (
            capo_connect.types.agent_contact_handling_config._serialize_json(
                value["agent_contact_handling_config"]
            )
        )
    return out


def _redact_sensitive(value: UpdateContactRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "additional_recipients" in value:
        import capo_connect.types.nullable_additional_recipients

        out["additional_recipients"] = (
            capo_connect.types.nullable_additional_recipients._redact_sensitive(
                value["additional_recipients"]
            )
        )
    return out
