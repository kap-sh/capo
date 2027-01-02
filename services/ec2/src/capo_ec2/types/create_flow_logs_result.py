"""Generated from Smithy shape ``com.amazonaws.ec2#CreateFlowLogsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.unsuccessful_item_set
    import capo_ec2.types.value_string_list


class CreateFlowLogsResult(TypedDict, closed=True):
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    flow_log_ids: NotRequired["capo_ec2.types.value_string_list.ValueStringList"]
    """<p>The IDs of the flow logs.</p>"""
    unsuccessful: NotRequired[
        "capo_ec2.types.unsuccessful_item_set.UnsuccessfulItemSet"
    ]
    """<p>Information about the flow logs that could not be created successfully.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CreateFlowLogsResult:
    out: CreateFlowLogsResult = {}  # type: ignore[typeddict-item]
    child_client_token = el.find("clientToken")
    if child_client_token is not None:
        out["client_token"] = str(child_client_token.text or "")
    child_flow_log_ids = el.find("flowLogIdSet")
    if child_flow_log_ids is not None:
        import capo_ec2.types.value_string_list

        out["flow_log_ids"] = capo_ec2.types.value_string_list._deserialize_ec2_query(
            child_flow_log_ids
        )
    child_unsuccessful = el.find("unsuccessful")
    if child_unsuccessful is not None:
        import capo_ec2.types.unsuccessful_item_set

        out["unsuccessful"] = (
            capo_ec2.types.unsuccessful_item_set._deserialize_ec2_query(
                child_unsuccessful
            )
        )
    return out
