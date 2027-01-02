"""Generated from Smithy shape ``com.amazonaws.qbusiness#DocumentAclMembership``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.document_acl_conditions
    import capo_qbusiness.types.member_relation


class DocumentAclMembership(TypedDict, closed=True):
    member_relation: NotRequired["capo_qbusiness.types.member_relation.MemberRelation"]
    """<p>The logical relation between members in the membership rule, determining how multiple conditions are combined.</p>"""
    conditions: NotRequired[
        "capo_qbusiness.types.document_acl_conditions.DocumentAclConditions"
    ]
    """<p>An array of conditions that define the membership rules. Each condition specifies criteria for users or groups to be included in this membership.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DocumentAclMembership:
    out: DocumentAclMembership = {}  # type: ignore[typeddict-item]
    if data.get("memberRelation") is not None:
        import capo_qbusiness.types.member_relation

        out["member_relation"] = capo_qbusiness.types.member_relation._deserialize_json(
            data["memberRelation"]
        )
    if data.get("conditions") is not None:
        import capo_qbusiness.types.document_acl_conditions

        out["conditions"] = (
            capo_qbusiness.types.document_acl_conditions._deserialize_json(
                data["conditions"]
            )
        )
    return out
