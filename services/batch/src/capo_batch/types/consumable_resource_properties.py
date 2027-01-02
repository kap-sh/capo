"""Generated from Smithy shape ``com.amazonaws.batch#ConsumableResourceProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.consumable_resource_list


class ConsumableResourceProperties(TypedDict, closed=True):
    consumable_resource_list: NotRequired[
        "capo_batch.types.consumable_resource_list.ConsumableResourceList"
    ]
    """<p>The list of consumable resources required by a job.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ConsumableResourceProperties) -> dict:
    out: dict = {}
    if "consumable_resource_list" in value:
        import capo_batch.types.consumable_resource_list

        out["consumableResourceList"] = (
            capo_batch.types.consumable_resource_list._serialize_json(
                value["consumable_resource_list"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ConsumableResourceProperties:
    out: ConsumableResourceProperties = {}  # type: ignore[typeddict-item]
    if data.get("consumableResourceList") is not None:
        import capo_batch.types.consumable_resource_list

        out["consumable_resource_list"] = (
            capo_batch.types.consumable_resource_list._deserialize_json(
                data["consumableResourceList"]
            )
        )
    return out
