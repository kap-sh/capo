"""Generated from Smithy shape ``com.amazonaws.connectcases#GetCaseRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.case_id
    import capo_connectcases.types.domain_id
    import capo_connectcases.types.field_identifier_list
    import capo_connectcases.types.identifier_type
    import capo_connectcases.types.next_token


class GetCaseRequest(TypedDict, closed=True):
    case_id: "capo_connectcases.types.case_id.CaseId"
    """<p>A unique identifier of the case.</p>"""
    domain_id: "capo_connectcases.types.domain_id.DomainId"
    """<p>The unique identifier of the Cases domain. </p>"""
    fields: "capo_connectcases.types.field_identifier_list.FieldIdentifierList"
    """<p>A list of unique field identifiers. To return all fields on the case, omit this list or provide an empty list. To return all fields, you must have permission to access every field on the case.</p>"""
    next_token: NotRequired["capo_connectcases.types.next_token.NextToken"]
    """<p>The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.</p>"""
    identifier_type: NotRequired[
        "capo_connectcases.types.identifier_type.IdentifierType"
    ]
    """<p>Specifies how to read <code>caseId</code>. To identify the case by its reference ID, set this to <code>NAME</code>. The default is <code>ID</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetCaseRequest) -> dict:
    out: dict = {}
    import capo_connectcases.types.field_identifier_list

    out["fields"] = capo_connectcases.types.field_identifier_list._serialize_json(
        value.get("fields", [])
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
