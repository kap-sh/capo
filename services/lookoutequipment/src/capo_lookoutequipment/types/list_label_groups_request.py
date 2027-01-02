"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#ListLabelGroupsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.label_group_name
    import capo_lookoutequipment.types.max_results
    import capo_lookoutequipment.types.next_token


class ListLabelGroupsRequest(TypedDict, closed=True):
    label_group_name_begins_with: NotRequired[
        "capo_lookoutequipment.types.label_group_name.LabelGroupName"
    ]
    """<p> The beginning of the name of the label groups to be listed. </p>"""
    next_token: NotRequired["capo_lookoutequipment.types.next_token.NextToken"]
    """<p> An opaque pagination token indicating where to continue the listing of label groups. </p>"""
    max_results: NotRequired["capo_lookoutequipment.types.max_results.MaxResults"]
    """<p> Specifies the maximum number of label groups to list. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListLabelGroupsRequest) -> dict:
    out: dict = {}
    if "label_group_name_begins_with" in value:
        out["LabelGroupNameBeginsWith"] = value["label_group_name_begins_with"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
