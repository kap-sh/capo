"""Generated from Smithy shape ``com.amazonaws.apiportal#PutProductSharingPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.policy_document
    import capo_apiportal.types.product_id
    import capo_apiportal.types.tags


class PutProductSharingPolicyRequest(TypedDict, closed=True):
    product_id: "capo_apiportal.types.product_id.ProductId"
    """The identifier of the product."""
    policy_document: "capo_apiportal.types.policy_document.PolicyDocument"
    """The sharing policy as a JSON resource policy document."""
    tags: NotRequired["capo_apiportal.types.tags.Tags"]


# --- restJson1 ser/de ---
def _serialize_json(value: PutProductSharingPolicyRequest) -> dict:
    out: dict = {}
    out["policyDocument"] = value["policy_document"]
    if "tags" in value:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags._serialize_json(value["tags"])
    return out
