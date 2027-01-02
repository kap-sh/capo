"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#TaskChannelSubtypeParameters``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.attributes
    import capo_connectcampaignsv2.types.contact_flow_id
    import capo_connectcampaignsv2.types.contact_id
    import capo_connectcampaignsv2.types.quick_connect_id
    import capo_connectcampaignsv2.types.segment_attributes
    import capo_connectcampaignsv2.types.task_description
    import capo_connectcampaignsv2.types.task_name
    import capo_connectcampaignsv2.types.task_references
    import capo_connectcampaignsv2.types.task_template_id
    import capo_connectcampaignsv2.types.time_stamp


class TaskChannelSubtypeParameters(TypedDict, closed=True):
    task_name: "capo_connectcampaignsv2.types.task_name.TaskName"
    task_description: NotRequired[
        "capo_connectcampaignsv2.types.task_description.TaskDescription"
    ]
    contact_flow_id: NotRequired[
        "capo_connectcampaignsv2.types.contact_flow_id.ContactFlowId"
    ]
    quick_connect_id: NotRequired[
        "capo_connectcampaignsv2.types.quick_connect_id.QuickConnectId"
    ]
    task_template_id: NotRequired[
        "capo_connectcampaignsv2.types.task_template_id.TaskTemplateId"
    ]
    attributes: NotRequired["capo_connectcampaignsv2.types.attributes.Attributes"]
    references: NotRequired[
        "capo_connectcampaignsv2.types.task_references.TaskReferences"
    ]
    scheduled_time: NotRequired["capo_connectcampaignsv2.types.time_stamp.TimeStamp"]
    previous_contact_id: NotRequired[
        "capo_connectcampaignsv2.types.contact_id.ContactId"
    ]
    related_contact_id: NotRequired[
        "capo_connectcampaignsv2.types.contact_id.ContactId"
    ]
    segment_attributes: NotRequired[
        "capo_connectcampaignsv2.types.segment_attributes.SegmentAttributes"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: TaskChannelSubtypeParameters) -> dict:
    out: dict = {}
    out["taskName"] = value["task_name"]
    if "task_description" in value:
        out["taskDescription"] = value["task_description"]
    if "contact_flow_id" in value:
        out["contactFlowId"] = value["contact_flow_id"]
    if "quick_connect_id" in value:
        out["quickConnectId"] = value["quick_connect_id"]
    if "task_template_id" in value:
        out["taskTemplateId"] = value["task_template_id"]
    if "attributes" in value:
        import capo_connectcampaignsv2.types.attributes

        out["attributes"] = capo_connectcampaignsv2.types.attributes._serialize_json(
            value["attributes"]
        )
    if "references" in value:
        import capo_connectcampaignsv2.types.task_references

        out["references"] = (
            capo_connectcampaignsv2.types.task_references._serialize_json(
                value["references"]
            )
        )
    if "scheduled_time" in value:
        import capo_connectcampaignsv2.types.time_stamp

        out["scheduledTime"] = capo_connectcampaignsv2.types.time_stamp._serialize_json(
            value["scheduled_time"]
        )
    if "previous_contact_id" in value:
        out["previousContactId"] = value["previous_contact_id"]
    if "related_contact_id" in value:
        out["relatedContactId"] = value["related_contact_id"]
    if "segment_attributes" in value:
        import capo_connectcampaignsv2.types.segment_attributes

        out["segmentAttributes"] = (
            capo_connectcampaignsv2.types.segment_attributes._serialize_json(
                value["segment_attributes"]
            )
        )
    return out


def _redact_sensitive(value: TaskChannelSubtypeParameters) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "attributes" in value:
        out["attributes"] = "*** Sensitive Data Redacted ***"
    return out
