"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#CurrentCapacity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.capacity_details


class CurrentCapacity(TypedDict, closed=True):
    search: NotRequired[
        "capo_opensearchserverless.types.capacity_details.CapacityDetails"
    ]
    """<p>The search capacity for the collection group.</p>"""
    indexing: NotRequired[
        "capo_opensearchserverless.types.capacity_details.CapacityDetails"
    ]
    """<p>The indexing capacity for the collection group.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CurrentCapacity:
    out: CurrentCapacity = {}  # type: ignore[typeddict-item]
    if data.get("search") is not None:
        import capo_opensearchserverless.types.capacity_details

        out["search"] = (
            capo_opensearchserverless.types.capacity_details._deserialize_aws_json_1_0(
                data["search"]
            )
        )
    if data.get("indexing") is not None:
        import capo_opensearchserverless.types.capacity_details

        out["indexing"] = (
            capo_opensearchserverless.types.capacity_details._deserialize_aws_json_1_0(
                data["indexing"]
            )
        )
    return out
