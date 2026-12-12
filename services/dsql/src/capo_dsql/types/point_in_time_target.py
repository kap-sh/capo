"""Generated from Smithy shape ``com.amazonaws.dsql#PointInTimeTarget``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_dsql.errors import DeserializationError, SerializationError
from capo_dsql.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import datetime

    import capo_dsql.types.timespec


class PointInTimeTargetTimestampMember(TypedDict, closed=True):
    timestamp: "datetime.datetime"


class PointInTimeTargetTimespecMember(TypedDict, closed=True):
    timespec: "capo_dsql.types.timespec.Timespec"


PointInTimeTarget: TypeAlias = (
    PointInTimeTargetTimestampMember
    | PointInTimeTargetTimespecMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: PointInTimeTarget) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PointInTimeTarget: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "timestamp" in value:
        import capo_dsql.types._prelude.timestamp

        return {
            "timestamp": capo_dsql.types._prelude.timestamp.serialize_json(
                value["timestamp"]
            )
        }
    elif "timespec" in value:
        import capo_dsql.types.timespec

        return {"timespec": capo_dsql.types.timespec.serialize_json(value["timespec"])}
    else:
        raise SerializationError("PointInTimeTarget: no variant present")


def deserialize_json(data: dict) -> PointInTimeTarget:
    if data.get("timestamp") is not None:
        import capo_dsql.types._prelude.timestamp

        return {
            "timestamp": capo_dsql.types._prelude.timestamp.deserialize_json(
                data["timestamp"]
            )
        }
    elif data.get("timespec") is not None:
        import capo_dsql.types.timespec

        return {"timespec": capo_dsql.types.timespec.deserialize_json(data["timespec"])}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("PointInTimeTarget: no recognized variant key")
