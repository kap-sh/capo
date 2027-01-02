"""Generated from Smithy shape ``com.amazonaws.odb#ListDbSystemShapesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.db_system_shape_list


class ListDbSystemShapesOutput(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""
    db_system_shapes: "capo_odb.types.db_system_shape_list.DbSystemShapeList"
    """<p>The list of shapes and their properties.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListDbSystemShapesOutput:
    out: ListDbSystemShapesOutput = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("dbSystemShapes") is not None:
        import capo_odb.types.db_system_shape_list

        out["db_system_shapes"] = (
            capo_odb.types.db_system_shape_list._deserialize_aws_json_1_0(
                data["dbSystemShapes"]
            )
        )
    else:
        out["db_system_shapes"] = []
    return out
