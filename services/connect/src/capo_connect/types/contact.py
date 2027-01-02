"""Generated from Smithy shape ``com.amazonaws.connect#Contact``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.additional_email_recipients
    import capo_connect.types.agent_contact_handling_config
    import capo_connect.types.agent_info
    import capo_connect.types.answering_machine_detection_status
    import capo_connect.types.arn
    import capo_connect.types.attributes
    import capo_connect.types.campaign
    import capo_connect.types.case_entries
    import capo_connect.types.channel
    import capo_connect.types.chat_metrics
    import capo_connect.types.contact_details
    import capo_connect.types.contact_evaluations
    import capo_connect.types.contact_id
    import capo_connect.types.contact_initiation_method
    import capo_connect.types.contact_lens
    import capo_connect.types.contact_tag_map
    import capo_connect.types.customer
    import capo_connect.types.customer_id
    import capo_connect.types.customer_voice_activity
    import capo_connect.types.description
    import capo_connect.types.disconnect_details
    import capo_connect.types.endpoint_info
    import capo_connect.types.global_resiliency_metadata
    import capo_connect.types.name
    import capo_connect.types.next_contacts
    import capo_connect.types.outbound_strategy
    import capo_connect.types.quality_metrics
    import capo_connect.types.queue_info
    import capo_connect.types.queue_priority
    import capo_connect.types.queue_time_adjustment_seconds
    import capo_connect.types.recordings
    import capo_connect.types.routing_criteria
    import capo_connect.types.segment_attributes
    import capo_connect.types.string
    import capo_connect.types.task_template_info_v2
    import capo_connect.types.timestamp
    import capo_connect.types.total_pause_count
    import capo_connect.types.total_pause_duration_in_seconds
    import capo_connect.types.voicemail_info
    import capo_connect.types.wisdom_info


class Contact(TypedDict, closed=True):
    arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) for the contact.</p>"""
    id: NotRequired["capo_connect.types.contact_id.ContactId"]
    """<p>The identifier for the contact.</p>"""
    initial_contact_id: NotRequired["capo_connect.types.contact_id.ContactId"]
    """<p>If this contact is related to other contacts, this is the ID of the initial contact.</p>"""
    previous_contact_id: NotRequired["capo_connect.types.contact_id.ContactId"]
    """<p>If this contact is not the first contact, this is the ID of the previous contact.</p>"""
    contact_association_id: NotRequired["capo_connect.types.contact_id.ContactId"]
    """<p>This is the root contactId which is used as a unique identifier for all subsequent contacts in a contact tree.</p>"""
    initiation_method: NotRequired[
        "capo_connect.types.contact_initiation_method.ContactInitiationMethod"
    ]
    """<p>Indicates how the contact was initiated.</p>"""
    name: NotRequired["capo_connect.types.name.Name"]
    """<p>The name of the contact.</p>"""
    description: NotRequired["capo_connect.types.description.Description"]
    """<p>The description of the contact.</p>"""
    channel: NotRequired["capo_connect.types.channel.Channel"]
    """<p>How the contact reached your contact center.</p>"""
    queue_info: NotRequired["capo_connect.types.queue_info.QueueInfo"]
    """<p>If this contact was queued, this contains information about the queue. </p>"""
    agent_info: NotRequired["capo_connect.types.agent_info.AgentInfo"]
    """<p>This field contains information about the agent who connected to the contact or, for outbound campaign contacts in preview dialing mode, the agent who accepted the contact.</p>"""
    initiation_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The date and time this contact was initiated, in UTC time. For <code>INBOUND</code>, this is when the contact arrived. For <code>OUTBOUND</code>, this is when the agent began dialing. For <code>CALLBACK</code>, this is when the callback contact was created. For <code>TRANSFER</code> and <code>QUEUE_TRANSFER</code>, this is when the transfer was initiated. For <code>API</code>, this is when the request arrived. For <code>EXTERNAL_OUTBOUND</code>, this is when the agent started dialing the external participant. For <code>MONITOR</code>, this is when the supervisor started listening to a contact.</p>"""
    disconnect_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The date and time that the customer endpoint disconnected from the current contact, in UTC time. In transfer scenarios, the DisconnectTimestamp of the previous contact indicates the date and time when that contact ended.</p>"""
    last_update_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when contact was last updated.</p>"""
    last_paused_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when the contact was last paused.</p>"""
    last_resumed_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when the contact was last resumed.</p>"""
    ring_start_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when ringing started for a campaign call.</p>"""
    total_pause_count: NotRequired[
        "capo_connect.types.total_pause_count.TotalPauseCount"
    ]
    """<p>Total pause count for a contact.</p>"""
    total_pause_duration_in_seconds: NotRequired[
        "capo_connect.types.total_pause_duration_in_seconds.TotalPauseDurationInSeconds"
    ]
    """<p>Total pause duration for a contact in seconds.</p>"""
    scheduled_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp, in Unix epoch time format, at which to start running the inbound flow. </p>"""
    related_contact_id: NotRequired["capo_connect.types.contact_id.ContactId"]
    """<p>The contactId that is <a href="https://docs.aws.amazon.com/connect/latest/adminguide/chat-persistence.html#relatedcontactid">related</a> to this contact.</p>"""
    wisdom_info: NotRequired["capo_connect.types.wisdom_info.WisdomInfo"]
    """<p>Information about Connect Customer Wisdom.</p>"""
    customer_id: NotRequired["capo_connect.types.customer_id.CustomerId"]
    """<p>The customer's identification number. For example, the <code>CustomerId</code> may be a customer number from your CRM. You can create a Lambda function to pull the unique customer ID of the caller from your CRM system. If you enable Connect Customer Voice ID capability, this attribute is populated with the <code>CustomerSpeakerId</code> of the caller.</p>"""
    customer_endpoint: NotRequired["capo_connect.types.endpoint_info.EndpointInfo"]
    """<p>The customer or external third party participant endpoint.</p>"""
    system_endpoint: NotRequired["capo_connect.types.endpoint_info.EndpointInfo"]
    """<p>The system endpoint. For <code>INBOUND</code>, this is the phone number or email address that the customer dialed. For <code>OUTBOUND</code> and <code>EXTERNAL_OUTBOUND</code>, this is the outbound caller ID number assigned to the outbound queue that is used to dial the customer. For callback, this shows up as Softphone for calls handled by agents with softphone.</p>"""
    queue_time_adjustment_seconds: NotRequired[
        "capo_connect.types.queue_time_adjustment_seconds.QueueTimeAdjustmentSeconds"
    ]
    """<p>An integer that represents the queue time adjust to be applied to the contact, in seconds (longer / larger queue time are routed preferentially). Cannot be specified if the QueuePriority is specified. Must be statically defined and a valid integer value.</p>"""
    queue_priority: NotRequired["capo_connect.types.queue_priority.QueuePriority"]
    """<p>An integer that represents the queue priority to be applied to the contact (lower priorities are routed preferentially). Cannot be specified if the QueueTimeAdjustmentSeconds is specified. Must be statically defined, must be larger than zero, and a valid integer value. Default Value is 5.</p>"""
    tags: NotRequired["capo_connect.types.contact_tag_map.ContactTagMap"]
    """<p>Tags associated with the contact. This contains both Amazon Web Services generated and user-defined tags.</p>"""
    connected_to_system_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when customer endpoint connected to Connect Customer.</p>"""
    routing_criteria: NotRequired["capo_connect.types.routing_criteria.RoutingCriteria"]
    """<p>Latest routing criteria on the contact.</p>"""
    customer: NotRequired["capo_connect.types.customer.Customer"]
    """<p>Information about the Customer on the contact.</p>"""
    campaign: NotRequired["capo_connect.types.campaign.Campaign"]
    answering_machine_detection_status: NotRequired[
        "capo_connect.types.answering_machine_detection_status.AnsweringMachineDetectionStatus"
    ]
    """<p>Indicates how an <a href="https://docs.aws.amazon.com/connect/latest/adminguide/how-to-create-campaigns.html">outbound campaign</a> call is actually disposed if the contact is connected to Connect Customer.</p>"""
    customer_voice_activity: NotRequired[
        "capo_connect.types.customer_voice_activity.CustomerVoiceActivity"
    ]
    """<p>Information about customer’s voice activity.</p>"""
    quality_metrics: NotRequired["capo_connect.types.quality_metrics.QualityMetrics"]
    """<p>Information about the quality of the participant's media connection.</p>"""
    chat_metrics: NotRequired["capo_connect.types.chat_metrics.ChatMetrics"]
    """<p>Information about how agent, bot, and customer interact in a chat contact.</p>"""
    disconnect_details: NotRequired[
        "capo_connect.types.disconnect_details.DisconnectDetails"
    ]
    """<p>Information about the call disconnect experience.</p>"""
    additional_email_recipients: NotRequired[
        "capo_connect.types.additional_email_recipients.AdditionalEmailRecipients"
    ]
    """<p>List of additional email addresses for an email contact.</p>"""
    segment_attributes: NotRequired[
        "capo_connect.types.segment_attributes.SegmentAttributes"
    ]
    """<p>A set of system defined key-value pairs stored on individual contact segments using an attribute map. The attributes are standard Connect Customer attributes and can be accessed in flows. Attribute keys can include only alphanumeric, -, and _ characters. This field can be used to show channel subtype. For example, <code>connect:Guide</code> or <code>connect:SMS</code>.</p>"""
    recordings: NotRequired["capo_connect.types.recordings.Recordings"]
    """<p>If recording was enabled, this is information about the recordings.</p>"""
    disconnect_reason: NotRequired["capo_connect.types.string.String"]
    """<p>The disconnect reason for the contact. For a list and description of all the possible disconnect reasons by channel, see DisconnectReason under <a href="https://docs.aws.amazon.com/connect/latest/adminguide/ctr-data-model.html#ctr-ContactTraceRecord">ContactTraceRecord</a> in the <i>Connect Customer Administrator Guide</i>. </p>"""
    contact_evaluations: NotRequired[
        "capo_connect.types.contact_evaluations.ContactEvaluations"
    ]
    """<p>Information about the contact evaluations where the key is the FormId, which is a unique identifier for the form.</p>"""
    task_template_info: NotRequired[
        "capo_connect.types.task_template_info_v2.TaskTemplateInfoV2"
    ]
    """<p>If this contact was created using a task template, this contains information about the task template.</p>"""
    cases: NotRequired["capo_connect.types.case_entries.CaseEntries"]
    """<p>A list of cases associated with the contact. This field is populated when one or more cases have been linked to the contact.</p>"""
    contact_details: NotRequired["capo_connect.types.contact_details.ContactDetails"]
    """<p>A map of string key/value pairs that contain user-defined attributes which are lightly typed within the contact. This object is used only for task contacts.</p>"""
    outbound_strategy: NotRequired[
        "capo_connect.types.outbound_strategy.OutboundStrategy"
    ]
    """<p>Information about the outbound strategy.</p>"""
    attributes: NotRequired["capo_connect.types.attributes.Attributes"]
    """<p>The attributes of the contact.</p>"""
    next_contacts: NotRequired["capo_connect.types.next_contacts.NextContacts"]
    """<p> List of next contact entries for the contact. </p>"""
    global_resiliency_metadata: NotRequired[
        "capo_connect.types.global_resiliency_metadata.GlobalResiliencyMetadata"
    ]
    """<p>Information about the global resiliency configuration for the contact, including traffic distribution details.</p>"""
    contact_lens: NotRequired["capo_connect.types.contact_lens.ContactLens"]
    """<p>Information about the conversational analytics configuration applied to the contact. This field is present only for contacts where conversational analytics is enabled in the contact flow.</p>"""
    voicemail_info: NotRequired["capo_connect.types.voicemail_info.VoicemailInfo"]
    """<p>If one or more voicemails were recorded for the contact, this contains information about the voicemails.</p>"""
    agent_contact_handling_config: NotRequired[
        "capo_connect.types.agent_contact_handling_config.AgentContactHandlingConfig"
    ]
    """<p>Information about how after contact work (ACW) is handled for the contact. This value is present only when it was set for the contact.</p> <p>This value reports the setting that was requested for the contact. It does not report whether the agent entered ACW.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Contact:
    out: Contact = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("InitialContactId") is not None:
        out["initial_contact_id"] = data["InitialContactId"]
    if data.get("PreviousContactId") is not None:
        out["previous_contact_id"] = data["PreviousContactId"]
    if data.get("ContactAssociationId") is not None:
        out["contact_association_id"] = data["ContactAssociationId"]
    if data.get("InitiationMethod") is not None:
        import capo_connect.types.contact_initiation_method

        out["initiation_method"] = (
            capo_connect.types.contact_initiation_method._deserialize_json(
                data["InitiationMethod"]
            )
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Channel") is not None:
        import capo_connect.types.channel

        out["channel"] = capo_connect.types.channel._deserialize_json(data["Channel"])
    if data.get("QueueInfo") is not None:
        import capo_connect.types.queue_info

        out["queue_info"] = capo_connect.types.queue_info._deserialize_json(
            data["QueueInfo"]
        )
    if data.get("AgentInfo") is not None:
        import capo_connect.types.agent_info

        out["agent_info"] = capo_connect.types.agent_info._deserialize_json(
            data["AgentInfo"]
        )
    if data.get("InitiationTimestamp") is not None:
        import capo_connect.types.timestamp

        out["initiation_timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["InitiationTimestamp"]
        )
    if data.get("DisconnectTimestamp") is not None:
        import capo_connect.types.timestamp

        out["disconnect_timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["DisconnectTimestamp"]
        )
    if data.get("LastUpdateTimestamp") is not None:
        import capo_connect.types.timestamp

        out["last_update_timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["LastUpdateTimestamp"]
        )
    if data.get("LastPausedTimestamp") is not None:
        import capo_connect.types.timestamp

        out["last_paused_timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["LastPausedTimestamp"]
        )
    if data.get("LastResumedTimestamp") is not None:
        import capo_connect.types.timestamp

        out["last_resumed_timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["LastResumedTimestamp"]
        )
    if data.get("RingStartTimestamp") is not None:
        import capo_connect.types.timestamp

        out["ring_start_timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["RingStartTimestamp"]
        )
    if data.get("TotalPauseCount") is not None:
        out["total_pause_count"] = data["TotalPauseCount"]
    if data.get("TotalPauseDurationInSeconds") is not None:
        out["total_pause_duration_in_seconds"] = data["TotalPauseDurationInSeconds"]
    if data.get("ScheduledTimestamp") is not None:
        import capo_connect.types.timestamp

        out["scheduled_timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["ScheduledTimestamp"]
        )
    if data.get("RelatedContactId") is not None:
        out["related_contact_id"] = data["RelatedContactId"]
    if data.get("WisdomInfo") is not None:
        import capo_connect.types.wisdom_info

        out["wisdom_info"] = capo_connect.types.wisdom_info._deserialize_json(
            data["WisdomInfo"]
        )
    if data.get("CustomerId") is not None:
        out["customer_id"] = data["CustomerId"]
    if data.get("CustomerEndpoint") is not None:
        import capo_connect.types.endpoint_info

        out["customer_endpoint"] = capo_connect.types.endpoint_info._deserialize_json(
            data["CustomerEndpoint"]
        )
    if data.get("SystemEndpoint") is not None:
        import capo_connect.types.endpoint_info

        out["system_endpoint"] = capo_connect.types.endpoint_info._deserialize_json(
            data["SystemEndpoint"]
        )
    if data.get("QueueTimeAdjustmentSeconds") is not None:
        out["queue_time_adjustment_seconds"] = data["QueueTimeAdjustmentSeconds"]
    if data.get("QueuePriority") is not None:
        out["queue_priority"] = data["QueuePriority"]
    if data.get("Tags") is not None:
        import capo_connect.types.contact_tag_map

        out["tags"] = capo_connect.types.contact_tag_map._deserialize_json(data["Tags"])
    if data.get("ConnectedToSystemTimestamp") is not None:
        import capo_connect.types.timestamp

        out["connected_to_system_timestamp"] = (
            capo_connect.types.timestamp._deserialize_json(
                data["ConnectedToSystemTimestamp"]
            )
        )
    if data.get("RoutingCriteria") is not None:
        import capo_connect.types.routing_criteria

        out["routing_criteria"] = capo_connect.types.routing_criteria._deserialize_json(
            data["RoutingCriteria"]
        )
    if data.get("Customer") is not None:
        import capo_connect.types.customer

        out["customer"] = capo_connect.types.customer._deserialize_json(
            data["Customer"]
        )
    if data.get("Campaign") is not None:
        import capo_connect.types.campaign

        out["campaign"] = capo_connect.types.campaign._deserialize_json(
            data["Campaign"]
        )
    if data.get("AnsweringMachineDetectionStatus") is not None:
        import capo_connect.types.answering_machine_detection_status

        out["answering_machine_detection_status"] = (
            capo_connect.types.answering_machine_detection_status._deserialize_json(
                data["AnsweringMachineDetectionStatus"]
            )
        )
    if data.get("CustomerVoiceActivity") is not None:
        import capo_connect.types.customer_voice_activity

        out["customer_voice_activity"] = (
            capo_connect.types.customer_voice_activity._deserialize_json(
                data["CustomerVoiceActivity"]
            )
        )
    if data.get("QualityMetrics") is not None:
        import capo_connect.types.quality_metrics

        out["quality_metrics"] = capo_connect.types.quality_metrics._deserialize_json(
            data["QualityMetrics"]
        )
    if data.get("ChatMetrics") is not None:
        import capo_connect.types.chat_metrics

        out["chat_metrics"] = capo_connect.types.chat_metrics._deserialize_json(
            data["ChatMetrics"]
        )
    if data.get("DisconnectDetails") is not None:
        import capo_connect.types.disconnect_details

        out["disconnect_details"] = (
            capo_connect.types.disconnect_details._deserialize_json(
                data["DisconnectDetails"]
            )
        )
    if data.get("AdditionalEmailRecipients") is not None:
        import capo_connect.types.additional_email_recipients

        out["additional_email_recipients"] = (
            capo_connect.types.additional_email_recipients._deserialize_json(
                data["AdditionalEmailRecipients"]
            )
        )
    if data.get("SegmentAttributes") is not None:
        import capo_connect.types.segment_attributes

        out["segment_attributes"] = (
            capo_connect.types.segment_attributes._deserialize_json(
                data["SegmentAttributes"]
            )
        )
    if data.get("Recordings") is not None:
        import capo_connect.types.recordings

        out["recordings"] = capo_connect.types.recordings._deserialize_json(
            data["Recordings"]
        )
    if data.get("DisconnectReason") is not None:
        out["disconnect_reason"] = data["DisconnectReason"]
    if data.get("ContactEvaluations") is not None:
        import capo_connect.types.contact_evaluations

        out["contact_evaluations"] = (
            capo_connect.types.contact_evaluations._deserialize_json(
                data["ContactEvaluations"]
            )
        )
    if data.get("TaskTemplateInfo") is not None:
        import capo_connect.types.task_template_info_v2

        out["task_template_info"] = (
            capo_connect.types.task_template_info_v2._deserialize_json(
                data["TaskTemplateInfo"]
            )
        )
    if data.get("Cases") is not None:
        import capo_connect.types.case_entries

        out["cases"] = capo_connect.types.case_entries._deserialize_json(data["Cases"])
    if data.get("ContactDetails") is not None:
        import capo_connect.types.contact_details

        out["contact_details"] = capo_connect.types.contact_details._deserialize_json(
            data["ContactDetails"]
        )
    if data.get("OutboundStrategy") is not None:
        import capo_connect.types.outbound_strategy

        out["outbound_strategy"] = (
            capo_connect.types.outbound_strategy._deserialize_json(
                data["OutboundStrategy"]
            )
        )
    if data.get("Attributes") is not None:
        import capo_connect.types.attributes

        out["attributes"] = capo_connect.types.attributes._deserialize_json(
            data["Attributes"]
        )
    if data.get("NextContacts") is not None:
        import capo_connect.types.next_contacts

        out["next_contacts"] = capo_connect.types.next_contacts._deserialize_json(
            data["NextContacts"]
        )
    if data.get("GlobalResiliencyMetadata") is not None:
        import capo_connect.types.global_resiliency_metadata

        out["global_resiliency_metadata"] = (
            capo_connect.types.global_resiliency_metadata._deserialize_json(
                data["GlobalResiliencyMetadata"]
            )
        )
    if data.get("ContactLens") is not None:
        import capo_connect.types.contact_lens

        out["contact_lens"] = capo_connect.types.contact_lens._deserialize_json(
            data["ContactLens"]
        )
    if data.get("VoicemailInfo") is not None:
        import capo_connect.types.voicemail_info

        out["voicemail_info"] = capo_connect.types.voicemail_info._deserialize_json(
            data["VoicemailInfo"]
        )
    if data.get("AgentContactHandlingConfig") is not None:
        import capo_connect.types.agent_contact_handling_config

        out["agent_contact_handling_config"] = (
            capo_connect.types.agent_contact_handling_config._deserialize_json(
                data["AgentContactHandlingConfig"]
            )
        )
    return out


def _redact_sensitive(value: Contact) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
