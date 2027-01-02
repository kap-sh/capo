"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#CustomPluginLocation``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.s3_location


class CustomPluginLocation(TypedDict, closed=True):
    s3_location: "capo_kafkaconnect.types.s3_location.S3Location"
    """<p>The S3 bucket Amazon Resource Name (ARN), file key, and object version of the plugin file stored in Amazon S3.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CustomPluginLocation) -> dict:
    out: dict = {}
    import capo_kafkaconnect.types.s3_location

    out["s3Location"] = capo_kafkaconnect.types.s3_location._serialize_json(
        value["s3_location"]
    )
    return out
