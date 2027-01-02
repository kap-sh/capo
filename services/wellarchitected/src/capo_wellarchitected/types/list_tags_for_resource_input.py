"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListTagsForResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.workload_arn


class ListTagsForResourceInput(TypedDict, closed=True):
    workload_arn: "capo_wellarchitected.types.workload_arn.WorkloadArn"


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceInput) -> dict:
    out: dict = {}
    return out
