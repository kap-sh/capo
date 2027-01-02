"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ListTagsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.resource_id_list
    import capo_cloudtrail.types.string


class ListTagsRequest(TypedDict, closed=True):
    resource_id_list: "capo_cloudtrail.types.resource_id_list.ResourceIdList"
    """<p>Specifies a list of trail, event data store, dashboard, or channel ARNs whose tags will be listed. The list has a limit of 20 ARNs.</p> <p> Example trail ARN format: <code>arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail</code> </p> <p>Example event data store ARN format: <code>arn:aws:cloudtrail:us-east-2:123456789012:eventdatastore/EXAMPLE-f852-4e8f-8bd1-bcf6cEXAMPLE</code> </p> <p>Example dashboard ARN format: <code>arn:aws:cloudtrail:us-east-1:123456789012:dashboard/exampleDash</code> </p> <p>Example channel ARN format: <code>arn:aws:cloudtrail:us-east-2:123456789012:channel/01234567890</code> </p>"""
    next_token: NotRequired["capo_cloudtrail.types.string.String"]
    """<p>Reserved for future use.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListTagsRequest) -> dict:
    out: dict = {}
    import capo_cloudtrail.types.resource_id_list

    out["ResourceIdList"] = (
        capo_cloudtrail.types.resource_id_list._serialize_aws_json_1_1(
            value["resource_id_list"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
