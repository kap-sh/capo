"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayMeteringPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.millisecond_date_time
    import capo_ec2.types.tag_list
    import capo_ec2.types.transit_gateway_id
    import capo_ec2.types.transit_gateway_metering_policy_id
    import capo_ec2.types.transit_gateway_metering_policy_state
    import capo_ec2.types.value_string_list


class TransitGatewayMeteringPolicy(TypedDict, closed=True):
    transit_gateway_metering_policy_id: NotRequired[
        "capo_ec2.types.transit_gateway_metering_policy_id.TransitGatewayMeteringPolicyId"
    ]
    """<p>The ID of the transit gateway metering policy.</p>"""
    transit_gateway_id: NotRequired[
        "capo_ec2.types.transit_gateway_id.TransitGatewayId"
    ]
    """<p>The ID of the transit gateway associated with the metering policy.</p>"""
    middlebox_attachment_ids: NotRequired[
        "capo_ec2.types.value_string_list.ValueStringList"
    ]
    """<p>The IDs of the middlebox attachments associated with the metering policy.</p>"""
    state: NotRequired[
        "capo_ec2.types.transit_gateway_metering_policy_state.TransitGatewayMeteringPolicyState"
    ]
    """<p>The state of the transit gateway metering policy.</p>"""
    update_effective_at: NotRequired[
        "capo_ec2.types.millisecond_date_time.MillisecondDateTime"
    ]
    """<p>The date and time when the metering policy update becomes effective.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags assigned to the transit gateway metering policy.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TransitGatewayMeteringPolicy:
    out: TransitGatewayMeteringPolicy = {}  # type: ignore[typeddict-item]
    child_transit_gateway_metering_policy_id = el.find("transitGatewayMeteringPolicyId")
    if child_transit_gateway_metering_policy_id is not None:
        out["transit_gateway_metering_policy_id"] = str(
            child_transit_gateway_metering_policy_id.text or ""
        )
    child_transit_gateway_id = el.find("transitGatewayId")
    if child_transit_gateway_id is not None:
        out["transit_gateway_id"] = str(child_transit_gateway_id.text or "")
    child_middlebox_attachment_ids = el.find("middleboxAttachmentIdSet")
    if child_middlebox_attachment_ids is not None:
        import capo_ec2.types.value_string_list

        out["middlebox_attachment_ids"] = (
            capo_ec2.types.value_string_list._deserialize_ec2_query(
                child_middlebox_attachment_ids
            )
        )
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.transit_gateway_metering_policy_state

        out["state"] = (
            capo_ec2.types.transit_gateway_metering_policy_state._deserialize_ec2_query(
                child_state
            )
        )
    child_update_effective_at = el.find("updateEffectiveAt")
    if child_update_effective_at is not None:
        import capo_ec2.types.millisecond_date_time

        out["update_effective_at"] = (
            capo_ec2.types.millisecond_date_time._deserialize_ec2_query(
                child_update_effective_at
            )
        )
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    return out
