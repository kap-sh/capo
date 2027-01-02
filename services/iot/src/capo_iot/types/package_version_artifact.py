"""Generated from Smithy shape ``com.amazonaws.iot#PackageVersionArtifact``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.s3_location


class PackageVersionArtifact(TypedDict, closed=True):
    s3_location: NotRequired["capo_iot.types.s3_location.S3Location"]


# --- restJson1 ser/de ---
def _serialize_json(value: PackageVersionArtifact) -> dict:
    out: dict = {}
    if "s3_location" in value:
        import capo_iot.types.s3_location

        out["s3Location"] = capo_iot.types.s3_location._serialize_json(
            value["s3_location"]
        )
    return out


def _deserialize_json(data: dict) -> PackageVersionArtifact:
    out: PackageVersionArtifact = {}  # type: ignore[typeddict-item]
    if data.get("s3Location") is not None:
        import capo_iot.types.s3_location

        out["s3_location"] = capo_iot.types.s3_location._deserialize_json(
            data["s3Location"]
        )
    return out
