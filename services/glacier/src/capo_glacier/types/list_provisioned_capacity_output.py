"""Generated from Smithy shape ``com.amazonaws.glacier#ListProvisionedCapacityOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glacier.types.provisioned_capacity_list


class ListProvisionedCapacityOutput(TypedDict, closed=True):
    provisioned_capacity_list: NotRequired[
        "capo_glacier.types.provisioned_capacity_list.ProvisionedCapacityList"
    ]
    """<p>The response body contains the following JSON fields.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListProvisionedCapacityOutput:
    out: ListProvisionedCapacityOutput = {}  # type: ignore[typeddict-item]
    if data.get("ProvisionedCapacityList") is not None:
        import capo_glacier.types.provisioned_capacity_list

        out["provisioned_capacity_list"] = (
            capo_glacier.types.provisioned_capacity_list._deserialize_json(
                data["ProvisionedCapacityList"]
            )
        )
    return out
