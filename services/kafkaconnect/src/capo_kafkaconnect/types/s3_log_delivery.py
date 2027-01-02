"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#S3LogDelivery``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__boolean
    import capo_kafkaconnect.types.__string


class S3LogDelivery(TypedDict, closed=True):
    bucket: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The name of the S3 bucket that is the destination for log delivery.</p>"""
    enabled: "capo_kafkaconnect.types.__boolean.__boolean"
    """<p>Specifies whether connector logs get sent to the specified Amazon S3 destination.</p>"""
    prefix: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The S3 prefix that is the destination for log delivery.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: S3LogDelivery) -> dict:
    out: dict = {}
    if "bucket" in value:
        out["bucket"] = value["bucket"]
    out["enabled"] = value.get("enabled", False)
    if "prefix" in value:
        out["prefix"] = value["prefix"]
    return out
