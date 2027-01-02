"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#ListContactsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_contacts.types.contact_alias
    import capo_ssm_contacts.types.contact_type
    import capo_ssm_contacts.types.max_results
    import capo_ssm_contacts.types.pagination_token


class ListContactsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_ssm_contacts.types.pagination_token.PaginationToken"]
    """<p>The pagination token to continue to the next page of results.</p>"""
    max_results: NotRequired["capo_ssm_contacts.types.max_results.MaxResults"]
    """<p>The maximum number of contacts and escalation plans per page of results.</p>"""
    alias_prefix: NotRequired["capo_ssm_contacts.types.contact_alias.ContactAlias"]
    """<p>Used to list only contacts who's aliases start with the specified prefix.</p>"""
    type: NotRequired["capo_ssm_contacts.types.contact_type.ContactType"]
    """<p>The type of contact.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListContactsRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "alias_prefix" in value:
        out["AliasPrefix"] = value["alias_prefix"]
    if "type" in value:
        import capo_ssm_contacts.types.contact_type

        out["Type"] = capo_ssm_contacts.types.contact_type._serialize_aws_json_1_1(
            value["type"]
        )
    return out
