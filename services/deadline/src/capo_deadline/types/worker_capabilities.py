"""Generated from Smithy shape ``com.amazonaws.deadline#WorkerCapabilities``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.worker_amount_capability_list
    import capo_deadline.types.worker_attribute_capability_list


class WorkerCapabilities(TypedDict, closed=True):
    amounts: (
        "capo_deadline.types.worker_amount_capability_list.WorkerAmountCapabilityList"
    )
    """The worker capabilities amounts on a list of worker capabilities."""
    attributes: "capo_deadline.types.worker_attribute_capability_list.WorkerAttributeCapabilityList"
    """The worker attribute capabilities in the list of attribute capabilities."""


# --- restJson1 ser/de ---
def _serialize_json(value: WorkerCapabilities) -> dict:
    out: dict = {}
    import capo_deadline.types.worker_amount_capability_list

    out["amounts"] = capo_deadline.types.worker_amount_capability_list._serialize_json(
        value["amounts"]
    )
    import capo_deadline.types.worker_attribute_capability_list

    out["attributes"] = (
        capo_deadline.types.worker_attribute_capability_list._serialize_json(
            value["attributes"]
        )
    )
    return out
