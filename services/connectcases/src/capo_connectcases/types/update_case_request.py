"""Generated from Smithy shape ``com.amazonaws.connectcases#UpdateCaseRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.case_id
    import capo_connectcases.types.case_status
    import capo_connectcases.types.case_title
    import capo_connectcases.types.customer_profile_arn
    import capo_connectcases.types.domain_id
    import capo_connectcases.types.field_value_list
    import capo_connectcases.types.identifier_type
    import capo_connectcases.types.user_union


class UpdateCaseRequest(TypedDict, closed=True):
    domain_id: "capo_connectcases.types.domain_id.DomainId"
    """<p>The unique identifier of the Cases domain. </p>"""
    case_id: "capo_connectcases.types.case_id.CaseId"
    """<p>A unique identifier of the case.</p>"""
    fields: "capo_connectcases.types.field_value_list.FieldValueList"
    """<p>An array of objects with <code>fieldId</code> (matching ListFields/DescribeField) and value union data, structured identical to <code>CreateCase</code>. You can omit this list when you update only the top-level <code>title</code>, <code>status</code>, or <code>customerId</code> parameters.</p>"""
    performed_by: NotRequired["capo_connectcases.types.user_union.UserUnion"]
    customer_id: NotRequired[
        "capo_connectcases.types.customer_profile_arn.CustomerProfileArn"
    ]
    """<p>The ARN of the customer profile to associate with the case. You can set it here or as the <code>customer_id</code> field in <code>fields</code>, but not both.</p>"""
    title: NotRequired["capo_connectcases.types.case_title.CaseTitle"]
    """<p>The new title of the case. You can set the title here or as the <code>title</code> field in <code>fields</code>, but not both.</p>"""
    status: NotRequired["capo_connectcases.types.case_status.CaseStatus"]
    """<p>The new status of the case. You can set the status here or as the <code>status</code> field in <code>fields</code>, but not both.</p>"""
    identifier_type: NotRequired[
        "capo_connectcases.types.identifier_type.IdentifierType"
    ]
    """<p>Specifies how to read <code>caseId</code>. To identify the case by its reference ID, set this to <code>NAME</code>. The default is <code>ID</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateCaseRequest) -> dict:
    out: dict = {}
    import capo_connectcases.types.field_value_list

    out["fields"] = capo_connectcases.types.field_value_list.serialize_json(
        value.get("fields", [])
    )
    if "performed_by" in value:
        import capo_connectcases.types.user_union

        out["performedBy"] = capo_connectcases.types.user_union.serialize_json(
            value["performed_by"]
        )
    if "customer_id" in value:
        out["customerId"] = value["customer_id"]
    if "title" in value:
        out["title"] = value["title"]
    if "status" in value:
        out["status"] = value["status"]
    return out


def deserialize_json(data: dict) -> UpdateCaseRequest:
    out: UpdateCaseRequest = {}  # type: ignore[typeddict-item]
    if data.get("domainId") is not None:
        out["domain_id"] = data["domainId"]
    else:
        out["domain_id"] = ""
    if data.get("caseId") is not None:
        out["case_id"] = data["caseId"]
    else:
        out["case_id"] = ""
    if data.get("fields") is not None:
        import capo_connectcases.types.field_value_list

        out["fields"] = capo_connectcases.types.field_value_list.deserialize_json(
            data["fields"]
        )
    else:
        out["fields"] = []
    if data.get("performedBy") is not None:
        import capo_connectcases.types.user_union

        out["performed_by"] = capo_connectcases.types.user_union.deserialize_json(
            data["performedBy"]
        )
    if data.get("customerId") is not None:
        out["customer_id"] = data["customerId"]
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("identifierType") is not None:
        out["identifier_type"] = data["identifierType"]
    return out


def redact_sensitive(value: UpdateCaseRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "performed_by" in value:
        import capo_connectcases.types.user_union

        out["performed_by"] = capo_connectcases.types.user_union.redact_sensitive(
            value["performed_by"]
        )
    if "title" in value:
        out["title"] = "*** Sensitive Data Redacted ***"
    return out
