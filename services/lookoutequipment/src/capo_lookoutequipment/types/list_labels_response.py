"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#ListLabelsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.label_summaries
    import capo_lookoutequipment.types.next_token


class ListLabelsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_lookoutequipment.types.next_token.NextToken"]
    """<p> An opaque pagination token indicating where to continue the listing of datasets. </p>"""
    label_summaries: NotRequired[
        "capo_lookoutequipment.types.label_summaries.LabelSummaries"
    ]
    """<p> A summary of the items in the label group. </p> <note> <p>If you don't supply the <code>LabelGroupName</code> request parameter, or if you supply the name of a label group that doesn't exist, <code>ListLabels</code> returns an empty array in <code>LabelSummaries</code>.</p> </note>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListLabelsResponse:
    out: ListLabelsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("LabelSummaries") is not None:
        import capo_lookoutequipment.types.label_summaries

        out["label_summaries"] = (
            capo_lookoutequipment.types.label_summaries._deserialize_aws_json_1_0(
                data["LabelSummaries"]
            )
        )
    return out
