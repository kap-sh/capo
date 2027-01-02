"""Generated from Smithy shape ``com.amazonaws.glue#MetadataKeyValuePair``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.metadata_key_string
    import capo_glue.types.metadata_value_string


class MetadataKeyValuePair(TypedDict, closed=True):
    metadata_key: NotRequired["capo_glue.types.metadata_key_string.MetadataKeyString"]
    """<p>A metadata key.</p>"""
    metadata_value: NotRequired[
        "capo_glue.types.metadata_value_string.MetadataValueString"
    ]
    """<p>A metadata key’s corresponding value.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MetadataKeyValuePair) -> dict:
    out: dict = {}
    if "metadata_key" in value:
        out["MetadataKey"] = value["metadata_key"]
    if "metadata_value" in value:
        out["MetadataValue"] = value["metadata_value"]
    return out
