"""Generated from Smithy shape ``com.amazonaws.dsql#ClusterSourceDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_dsql.errors import DeserializationError, SerializationError
from capo_dsql.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_dsql.types.point_in_time_source_details


class ClusterSourceDetailsPointInTimeMember(TypedDict, closed=True):
    pointInTime: "capo_dsql.types.point_in_time_source_details.PointInTimeSourceDetails"


ClusterSourceDetails: TypeAlias = (
    ClusterSourceDetailsPointInTimeMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: ClusterSourceDetails) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ClusterSourceDetails: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "pointInTime" in value:
        import capo_dsql.types.point_in_time_source_details

        return {
            "pointInTime": capo_dsql.types.point_in_time_source_details.serialize_json(
                value["pointInTime"]
            )
        }
    else:
        raise SerializationError("ClusterSourceDetails: no variant present")


def deserialize_json(data: dict) -> ClusterSourceDetails:
    if data.get("pointInTime") is not None:
        import capo_dsql.types.point_in_time_source_details

        return {
            "pointInTime": capo_dsql.types.point_in_time_source_details.deserialize_json(
                data["pointInTime"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ClusterSourceDetails: no recognized variant key")
