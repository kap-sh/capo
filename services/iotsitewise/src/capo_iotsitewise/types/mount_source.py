"""Generated from Smithy shape ``com.amazonaws.iotsitewise#MountSource``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_iotsitewise.errors import DeserializationError, SerializationError
from capo_iotsitewise.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_iotsitewise.types.s3_access_point_source


class MountSourceS3AccessPointMember(TypedDict, closed=True):
    s3AccessPoint: "capo_iotsitewise.types.s3_access_point_source.S3AccessPointSource"


MountSource: TypeAlias = MountSourceS3AccessPointMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: MountSource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"MountSource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "s3AccessPoint" in value:
        import capo_iotsitewise.types.s3_access_point_source

        return {
            "s3AccessPoint": capo_iotsitewise.types.s3_access_point_source._serialize_json(
                value["s3AccessPoint"]
            )
        }
    else:
        raise SerializationError("MountSource: no variant present")


def _deserialize_json(data: dict) -> MountSource:
    if data.get("s3AccessPoint") is not None:
        import capo_iotsitewise.types.s3_access_point_source

        return {
            "s3AccessPoint": capo_iotsitewise.types.s3_access_point_source._deserialize_json(
                data["s3AccessPoint"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("MountSource: no recognized variant key")
