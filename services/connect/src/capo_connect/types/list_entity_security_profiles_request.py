"""Generated from Smithy shape ``com.amazonaws.connect#ListEntitySecurityProfilesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.entity_arn
    import capo_connect.types.entity_type
    import capo_connect.types.instance_id
    import capo_connect.types.max_result100
    import capo_connect.types.next_token2500


class ListEntitySecurityProfilesRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p> The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon Resource Name (ARN) of the instance. </p>"""
    entity_type: "capo_connect.types.entity_type.EntityType"
    """<p> Only supported type is AI_AGENT. </p>"""
    entity_arn: "capo_connect.types.entity_arn.EntityArn"
    """<p> ARN of a Q in Connect AI Agent. </p>"""
    next_token: NotRequired["capo_connect.types.next_token2500.NextToken2500"]
    """<p> The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. </p>"""
    max_results: NotRequired["capo_connect.types.max_result100.MaxResult100"]
    """<p> The maximum number of results to return per page. The default MaxResult size is 100. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListEntitySecurityProfilesRequest) -> dict:
    out: dict = {}
    import capo_connect.types.entity_type

    out["EntityType"] = capo_connect.types.entity_type._serialize_json(
        value["entity_type"]
    )
    out["EntityArn"] = value["entity_arn"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
