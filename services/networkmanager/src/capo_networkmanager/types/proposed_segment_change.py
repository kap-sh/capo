"""Generated from Smithy shape ``com.amazonaws.networkmanager#ProposedSegmentChange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.integer
    import capo_networkmanager.types.tag_list


class ProposedSegmentChange(TypedDict, closed=True):
    tags: NotRequired["capo_networkmanager.types.tag_list.TagList"]
    """<p>The list of key-value tags that changed for the segment.</p>"""
    attachment_policy_rule_number: NotRequired[
        "capo_networkmanager.types.integer.Integer"
    ]
    """<p>The rule number in the policy document that applies to this change.</p>"""
    segment_name: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The name of the segment to change.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProposedSegmentChange:
    out: ProposedSegmentChange = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_networkmanager.types.tag_list

        out["tags"] = capo_networkmanager.types.tag_list._deserialize_json(data["Tags"])
    if data.get("AttachmentPolicyRuleNumber") is not None:
        out["attachment_policy_rule_number"] = data["AttachmentPolicyRuleNumber"]
    if data.get("SegmentName") is not None:
        out["segment_name"] = data["SegmentName"]
    return out
