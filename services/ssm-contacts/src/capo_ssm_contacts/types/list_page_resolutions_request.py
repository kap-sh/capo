"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#ListPageResolutionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_contacts.types.pagination_token
    import capo_ssm_contacts.types.ssm_contacts_arn


class ListPageResolutionsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_ssm_contacts.types.pagination_token.PaginationToken"]
    """<p>A token to start the list. Use this token to get the next set of results.</p>"""
    page_id: "capo_ssm_contacts.types.ssm_contacts_arn.SsmContactsArn"
    """<p>The Amazon Resource Name (ARN) of the contact engaged for the incident.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListPageResolutionsRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    out["PageId"] = value["page_id"]
    return out
