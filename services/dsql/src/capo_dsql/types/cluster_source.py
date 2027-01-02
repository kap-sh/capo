"""Generated from Smithy shape ``com.amazonaws.dsql#ClusterSource``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_dsql.errors import SerializationError
from capo_dsql.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_dsql.types.point_in_time_source


class ClusterSourcePointInTimeMember(TypedDict, closed=True):
    pointInTime: "capo_dsql.types.point_in_time_source.PointInTimeSource"


ClusterSource: TypeAlias = ClusterSourcePointInTimeMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: ClusterSource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ClusterSource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "pointInTime" in value:
        import capo_dsql.types.point_in_time_source

        return {
            "pointInTime": capo_dsql.types.point_in_time_source._serialize_json(
                value["pointInTime"]
            )
        }
    else:
        raise SerializationError("ClusterSource: no variant present")
