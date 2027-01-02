"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchListObjectPoliciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.next_token
    import capo_clouddirectory.types.object_identifier_list


class BatchListObjectPoliciesResponse(TypedDict, closed=True):
    attached_policy_ids: NotRequired[
        "capo_clouddirectory.types.object_identifier_list.ObjectIdentifierList"
    ]
    """<p>A list of policy <code>ObjectIdentifiers</code>, that are attached to the object.</p>"""
    next_token: NotRequired["capo_clouddirectory.types.next_token.NextToken"]
    """<p>The pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchListObjectPoliciesResponse:
    out: BatchListObjectPoliciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("AttachedPolicyIds") is not None:
        import capo_clouddirectory.types.object_identifier_list

        out["attached_policy_ids"] = (
            capo_clouddirectory.types.object_identifier_list._deserialize_json(
                data["AttachedPolicyIds"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
