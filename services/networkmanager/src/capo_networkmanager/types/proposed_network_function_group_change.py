"""Generated from Smithy shape ``com.amazonaws.networkmanager#ProposedNetworkFunctionGroupChange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.integer
    import capo_networkmanager.types.tag_list


class ProposedNetworkFunctionGroupChange(TypedDict, closed=True):
    tags: NotRequired["capo_networkmanager.types.tag_list.TagList"]
    """<p>The list of proposed changes to the key-value tags associated with the network function group.</p>"""
    attachment_policy_rule_number: NotRequired[
        "capo_networkmanager.types.integer.Integer"
    ]
    """<p>The proposed new attachment policy rule number for the network function group.</p>"""
    network_function_group_name: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The proposed name change for the network function group name.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProposedNetworkFunctionGroupChange:
    out: ProposedNetworkFunctionGroupChange = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_networkmanager.types.tag_list

        out["tags"] = capo_networkmanager.types.tag_list._deserialize_json(data["Tags"])
    if data.get("AttachmentPolicyRuleNumber") is not None:
        out["attachment_policy_rule_number"] = data["AttachmentPolicyRuleNumber"]
    if data.get("NetworkFunctionGroupName") is not None:
        out["network_function_group_name"] = data["NetworkFunctionGroupName"]
    return out
