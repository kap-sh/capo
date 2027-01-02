"""Generated from Smithy shape ``com.amazonaws.imagebuilder#Logging``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.s3_logs


class Logging(TypedDict, closed=True):
    s3_logs: NotRequired["capo_imagebuilder.types.s3_logs.S3Logs"]
    """<p>The Amazon S3 logging configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Logging) -> dict:
    out: dict = {}
    if "s3_logs" in value:
        import capo_imagebuilder.types.s3_logs

        out["s3Logs"] = capo_imagebuilder.types.s3_logs._serialize_json(
            value["s3_logs"]
        )
    return out


def _deserialize_json(data: dict) -> Logging:
    out: Logging = {}  # type: ignore[typeddict-item]
    if data.get("s3Logs") is not None:
        import capo_imagebuilder.types.s3_logs

        out["s3_logs"] = capo_imagebuilder.types.s3_logs._deserialize_json(
            data["s3Logs"]
        )
    return out
