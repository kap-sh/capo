"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListTagsForResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.workload_arn


class ListTagsForResourceInput(TypedDict, closed=True):
    workload_arn: "capo_wellarchitected.types.workload_arn.WorkloadArn"


# --- restJson1 ser/de ---
def serialize_json(value: ListTagsForResourceInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListTagsForResourceInput:
    out: ListTagsForResourceInput = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadArn") is not None:
        out["workload_arn"] = data["WorkloadArn"]
    else:
        out["workload_arn"] = ""
    return out
