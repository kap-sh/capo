"""Generated from Smithy shape ``com.amazonaws.connectcases#CreateCaseRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.case_status
    import capo_connectcases.types.case_title
    import capo_connectcases.types.customer_profile_arn
    import capo_connectcases.types.domain_id
    import capo_connectcases.types.field_value_list
    import capo_connectcases.types.mutable_tags
    import capo_connectcases.types.template_id
    import capo_connectcases.types.template_name
    import capo_connectcases.types.user_union


class CreateCaseRequest(TypedDict, closed=True):
    domain_id: "capo_connectcases.types.domain_id.DomainId"
    """<p>The unique identifier of the Cases domain. </p>"""
    template_id: "capo_connectcases.types.template_id.TemplateId"
    """<p>A unique identifier of a template. Provide <code>templateId</code> or <code>templateName</code>, not both.</p>"""
    fields: "capo_connectcases.types.field_value_list.FieldValueList"
    """<p>An array of objects with field ID (matching ListFields/DescribeField) and value union data. You can identify a field by its name instead of its ID. You can omit this list when the top-level <code>title</code>, <code>status</code>, and <code>customerId</code> parameters provide all the values that you set.</p>"""
    client_token: NotRequired["str"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided, the Amazon Web Services SDK populates this field. For more information about idempotency, see <a href="https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/">Making retries safe with idempotent APIs</a>.</p>"""
    performed_by: NotRequired["capo_connectcases.types.user_union.UserUnion"]
    tags: NotRequired["capo_connectcases.types.mutable_tags.MutableTags"]
    """<p>A map of key-value pairs that represent tags on a resource. Tags are used to organize, track, or control access for this resource.</p>"""
    customer_id: NotRequired[
        "capo_connectcases.types.customer_profile_arn.CustomerProfileArn"
    ]
    """<p>The ARN of the customer profile to associate with the case. You can set it here or as the <code>customer_id</code> field in <code>fields</code>, but not both.</p>"""
    title: NotRequired["capo_connectcases.types.case_title.CaseTitle"]
    """<p>The title of the case. You can set the title here or as the <code>title</code> field in <code>fields</code>, but not both.</p>"""
    status: NotRequired["capo_connectcases.types.case_status.CaseStatus"]
    """<p>The status of the case. You can set the status here or as the <code>status</code> field in <code>fields</code>, but not both.</p>"""
    template_name: NotRequired["capo_connectcases.types.template_name.TemplateName"]
    """<p>The name of the template. You can provide <code>templateName</code> instead of <code>templateId</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateCaseRequest) -> dict:
    out: dict = {}
    out["templateId"] = value.get("template_id", "NULL")
    import capo_connectcases.types.field_value_list

    out["fields"] = capo_connectcases.types.field_value_list.serialize_json(
        value.get("fields", [])
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "performed_by" in value:
        import capo_connectcases.types.user_union

        out["performedBy"] = capo_connectcases.types.user_union.serialize_json(
            value["performed_by"]
        )
    if "tags" in value:
        import capo_connectcases.types.mutable_tags

        out["tags"] = capo_connectcases.types.mutable_tags.serialize_json(value["tags"])
    if "customer_id" in value:
        out["customerId"] = value["customer_id"]
    if "title" in value:
        out["title"] = value["title"]
    if "status" in value:
        out["status"] = value["status"]
    if "template_name" in value:
        out["templateName"] = value["template_name"]
    return out


def deserialize_json(data: dict) -> CreateCaseRequest:
    out: CreateCaseRequest = {}  # type: ignore[typeddict-item]
    if data.get("domainId") is not None:
        out["domain_id"] = data["domainId"]
    else:
        out["domain_id"] = ""
    if data.get("templateId") is not None:
        out["template_id"] = data["templateId"]
    else:
        out["template_id"] = "NULL"
    if data.get("fields") is not None:
        import capo_connectcases.types.field_value_list

        out["fields"] = capo_connectcases.types.field_value_list.deserialize_json(
            data["fields"]
        )
    else:
        out["fields"] = []
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("performedBy") is not None:
        import capo_connectcases.types.user_union

        out["performed_by"] = capo_connectcases.types.user_union.deserialize_json(
            data["performedBy"]
        )
    if data.get("tags") is not None:
        import capo_connectcases.types.mutable_tags

        out["tags"] = capo_connectcases.types.mutable_tags.deserialize_json(
            data["tags"]
        )
    if data.get("customerId") is not None:
        out["customer_id"] = data["customerId"]
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("templateName") is not None:
        out["template_name"] = data["templateName"]
    return out


def redact_sensitive(value: CreateCaseRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "performed_by" in value:
        import capo_connectcases.types.user_union

        out["performed_by"] = capo_connectcases.types.user_union.redact_sensitive(
            value["performed_by"]
        )
    if "title" in value:
        out["title"] = "*** Sensitive Data Redacted ***"
    return out
