"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#S3LogDeliveryDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__boolean
    import capo_kafkaconnect.types.__string


class S3LogDeliveryDescription(TypedDict, closed=True):
    bucket: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The name of the S3 bucket that is the destination for log delivery.</p>"""
    enabled: "capo_kafkaconnect.types.__boolean.__boolean"
    """<p>Specifies whether connector logs get sent to the specified Amazon S3 destination.</p>"""
    prefix: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The S3 prefix that is the destination for log delivery.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> S3LogDeliveryDescription:
    out: S3LogDeliveryDescription = {}  # type: ignore[typeddict-item]
    if data.get("bucket") is not None:
        out["bucket"] = data["bucket"]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    else:
        out["enabled"] = False
    if data.get("prefix") is not None:
        out["prefix"] = data["prefix"]
    return out
