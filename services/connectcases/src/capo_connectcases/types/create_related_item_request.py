"""Generated from Smithy shape ``com.amazonaws.connectcases#CreateRelatedItemRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.case_id
    import capo_connectcases.types.domain_id
    import capo_connectcases.types.identifier_type
    import capo_connectcases.types.related_item_input_content
    import capo_connectcases.types.related_item_type
    import capo_connectcases.types.user_union


class CreateRelatedItemRequest(TypedDict, closed=True):
    domain_id: "capo_connectcases.types.domain_id.DomainId"
    """<p>The unique identifier of the Cases domain. </p>"""
    case_id: "capo_connectcases.types.case_id.CaseId"
    """<p>A unique identifier of the case.</p>"""
    type: "capo_connectcases.types.related_item_type.RelatedItemType"
    """<p>The type of a related item.</p>"""
    content: (
        "capo_connectcases.types.related_item_input_content.RelatedItemInputContent"
    )
    """<p>The content of a related item to be created.</p>"""
    performed_by: NotRequired["capo_connectcases.types.user_union.UserUnion"]
    """<p>Represents the creator of the related item.</p>"""
    identifier_type: NotRequired[
        "capo_connectcases.types.identifier_type.IdentifierType"
    ]
    """<p>Specifies how to read <code>caseId</code>. To identify the case by its reference ID, set this to <code>NAME</code>. The default is <code>ID</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateRelatedItemRequest) -> dict:
    out: dict = {}
    out["type"] = value["type"]
    import capo_connectcases.types.related_item_input_content

    out["content"] = capo_connectcases.types.related_item_input_content._serialize_json(
        value["content"]
    )
    if "performed_by" in value:
        import capo_connectcases.types.user_union

        out["performedBy"] = capo_connectcases.types.user_union._serialize_json(
            value["performed_by"]
        )
    return out


def _redact_sensitive(value: CreateRelatedItemRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "content" in value:
        import capo_connectcases.types.related_item_input_content

        out["content"] = (
            capo_connectcases.types.related_item_input_content._redact_sensitive(
                value["content"]
            )
        )
    if "performed_by" in value:
        import capo_connectcases.types.user_union

        out["performed_by"] = capo_connectcases.types.user_union._redact_sensitive(
            value["performed_by"]
        )
    return out
