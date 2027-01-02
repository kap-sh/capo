"""Generated from Smithy shape ``com.amazonaws.datazone#SourceLocation``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_datazone.errors import DeserializationError, SerializationError
from capo_datazone.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_datazone.types.s3_files_location
    import capo_datazone.types.s3_source_location


class SourceLocationS3Member(TypedDict, closed=True):
    s3: "capo_datazone.types.s3_source_location.S3SourceLocation"


class SourceLocationS3FilesMember(TypedDict, closed=True):
    s3Files: "capo_datazone.types.s3_files_location.S3FilesLocation"


SourceLocation: TypeAlias = (
    SourceLocationS3Member | SourceLocationS3FilesMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: SourceLocation) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SourceLocation: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "s3" in value:
        return {"s3": value["s3"]}
    elif "s3Files" in value:
        import capo_datazone.types.s3_files_location

        return {
            "s3Files": capo_datazone.types.s3_files_location._serialize_json(
                value["s3Files"]
            )
        }
    else:
        raise SerializationError("SourceLocation: no variant present")


def _deserialize_json(data: dict) -> SourceLocation:
    if data.get("s3") is not None:
        return {"s3": data["s3"]}
    elif data.get("s3Files") is not None:
        import capo_datazone.types.s3_files_location

        return {
            "s3Files": capo_datazone.types.s3_files_location._deserialize_json(
                data["s3Files"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SourceLocation: no recognized variant key")


def _redact_sensitive(value: SourceLocation) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "s3" in value:
        out["s3"] = "*** Sensitive Data Redacted ***"
    if "s3Files" in value:
        import capo_datazone.types.s3_files_location

        out["s3Files"] = capo_datazone.types.s3_files_location._redact_sensitive(
            value["s3Files"]
        )
    return out
