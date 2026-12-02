"""Generated from Smithy shape ``com.amazonaws.apiportal#GetProductSharingPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.policy_document
    import capo_apiportal.types.product_id
    import capo_apiportal.types.tags


class GetProductSharingPolicyResponse(TypedDict, closed=True):
    product_id: "capo_apiportal.types.product_id.ProductId"
    """The identifier of the product."""
    policy_document: "capo_apiportal.types.policy_document.PolicyDocument"
    """The sharing policy as a JSON resource policy document."""
    tags: NotRequired["capo_apiportal.types.tags.Tags"]


# --- restJson1 ser/de ---
def serialize_json(value: GetProductSharingPolicyResponse) -> dict:
    out: dict = {}
    out["productId"] = value["product_id"]
    out["policyDocument"] = value["policy_document"]
    if "tags" in value:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> GetProductSharingPolicyResponse:
    out: GetProductSharingPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("productId") is not None:
        out["product_id"] = data["productId"]
    else:
        out["product_id"] = ""
    if data.get("policyDocument") is not None:
        out["policy_document"] = data["policyDocument"]
    else:
        out["policy_document"] = ""
    if data.get("tags") is not None:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags.deserialize_json(data["tags"])
    return out
