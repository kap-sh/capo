"""Generated from Smithy shape ``com.amazonaws.acm#ListInventoryRelatedResourcesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.content_hash_identifier


class ListInventoryRelatedResourcesInput(TypedDict, closed=True):
    certificate_identifier: (
        "capo_acm.types.content_hash_identifier.ContentHashIdentifier"
    )
    """The identifier of the certificate whose related resources to list, as SearchInventory returns it."""
    max_results: NotRequired["int"]
    """The maximum number of related resources to return, 1 to 100. Defaults to 25."""
    next_token: NotRequired["str"]
    """The NextToken from the previous response, to read the next page."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListInventoryRelatedResourcesInput) -> dict:
    out: dict = {}
    out["CertificateIdentifier"] = value["certificate_identifier"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListInventoryRelatedResourcesInput:
    out: ListInventoryRelatedResourcesInput = {}  # type: ignore[typeddict-item]
    if data.get("CertificateIdentifier") is not None:
        out["certificate_identifier"] = data["CertificateIdentifier"]
    else:
        out["certificate_identifier"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
