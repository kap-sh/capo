"""Generated from Smithy shape ``com.amazonaws.lakeformation#GetTableObjectsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.partitioned_table_objects_list
    import capo_lakeformation.types.token_string


class GetTableObjectsResponse(TypedDict, closed=True):
    objects: NotRequired[
        "capo_lakeformation.types.partitioned_table_objects_list.PartitionedTableObjectsList"
    ]
    """<p>A list of objects organized by partition keys.</p>"""
    next_token: NotRequired["capo_lakeformation.types.token_string.TokenString"]
    """<p>A continuation token indicating whether additional data is available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTableObjectsResponse:
    out: GetTableObjectsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Objects") is not None:
        import capo_lakeformation.types.partitioned_table_objects_list

        out["objects"] = (
            capo_lakeformation.types.partitioned_table_objects_list._deserialize_json(
                data["Objects"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
