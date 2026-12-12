"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#ListBusinessPlanAttachmentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.attachment_summary_list
    import capo_partnercentral_account.types.next_token


class ListBusinessPlanAttachmentsResponse(TypedDict, closed=True):
    attachment_summary_list: "capo_partnercentral_account.types.attachment_summary_list.AttachmentSummaryList"
    """<p>The attachments on this page, in file name order. A page can contain fewer results than <code>MaxResults</code>, or none, while more results remain.</p>"""
    next_token: NotRequired["capo_partnercentral_account.types.next_token.NextToken"]
    """<p>The token for the next page of results. A page can contain fewer results than <code>MaxResults</code>, or none, while more results remain. The response doesn't include this field when there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListBusinessPlanAttachmentsResponse) -> dict:
    out: dict = {}
    import capo_partnercentral_account.types.attachment_summary_list

    out["AttachmentSummaryList"] = (
        capo_partnercentral_account.types.attachment_summary_list.serialize_aws_json_1_0(
            value["attachment_summary_list"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_0(data: dict) -> ListBusinessPlanAttachmentsResponse:
    out: ListBusinessPlanAttachmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AttachmentSummaryList") is not None:
        import capo_partnercentral_account.types.attachment_summary_list

        out["attachment_summary_list"] = (
            capo_partnercentral_account.types.attachment_summary_list.deserialize_aws_json_1_0(
                data["AttachmentSummaryList"]
            )
        )
    else:
        out["attachment_summary_list"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
