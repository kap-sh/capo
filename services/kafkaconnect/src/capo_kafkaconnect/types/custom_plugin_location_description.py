"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#CustomPluginLocationDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.s3_location_description


class CustomPluginLocationDescription(TypedDict, closed=True):
    s3_location: NotRequired[
        "capo_kafkaconnect.types.s3_location_description.S3LocationDescription"
    ]
    """<p>The S3 bucket Amazon Resource Name (ARN), file key, and object version of the plugin file stored in Amazon S3.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CustomPluginLocationDescription:
    out: CustomPluginLocationDescription = {}  # type: ignore[typeddict-item]
    if data.get("s3Location") is not None:
        import capo_kafkaconnect.types.s3_location_description

        out["s3_location"] = (
            capo_kafkaconnect.types.s3_location_description._deserialize_json(
                data["s3Location"]
            )
        )
    return out
