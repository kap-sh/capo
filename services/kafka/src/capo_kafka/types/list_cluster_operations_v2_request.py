"""Generated from Smithy shape ``com.amazonaws.kafka#ListClusterOperationsV2Request``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.max_results


class ListClusterOperationsV2Request(TypedDict, closed=True):
    cluster_arn: "capo_kafka.types.__string.__string"
    """The arn of the cluster whose operations are being requested."""
    max_results: NotRequired["capo_kafka.types.max_results.MaxResults"]
    """The maxResults of the query."""
    next_token: NotRequired["capo_kafka.types.__string.__string"]
    """The nextToken of the query."""


# --- restJson1 ser/de ---
def _serialize_json(value: ListClusterOperationsV2Request) -> dict:
    out: dict = {}
    return out
