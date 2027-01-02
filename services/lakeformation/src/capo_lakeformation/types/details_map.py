"""Generated from Smithy shape ``com.amazonaws.lakeformation#DetailsMap``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.resource_share_list


class DetailsMap(TypedDict, closed=True):
    resource_share: NotRequired[
        "capo_lakeformation.types.resource_share_list.ResourceShareList"
    ]
    """<p>A resource share ARN for a catalog resource shared through RAM.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DetailsMap:
    out: DetailsMap = {}  # type: ignore[typeddict-item]
    if data.get("ResourceShare") is not None:
        import capo_lakeformation.types.resource_share_list

        out["resource_share"] = (
            capo_lakeformation.types.resource_share_list._deserialize_json(
                data["ResourceShare"]
            )
        )
    return out
