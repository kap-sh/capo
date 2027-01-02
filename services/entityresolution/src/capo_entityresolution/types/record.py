"""Generated from Smithy shape ``com.amazonaws.entityresolution#Record``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_entityresolution.types.input_source_arn
    import capo_entityresolution.types.record_attribute_map_string255
    import capo_entityresolution.types.unique_id


class Record(TypedDict, closed=True):
    input_source_arn: "capo_entityresolution.types.input_source_arn.InputSourceARN"
    """<p> The input source ARN of the record.</p>"""
    unique_id: "capo_entityresolution.types.unique_id.UniqueId"
    """<p> The unique ID of the record.</p>"""
    record_attribute_map: "capo_entityresolution.types.record_attribute_map_string255.RecordAttributeMapString255"
    """<p> The record's attribute map.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Record) -> dict:
    out: dict = {}
    out["inputSourceARN"] = value["input_source_arn"]
    out["uniqueId"] = value["unique_id"]
    import capo_entityresolution.types.record_attribute_map_string255

    out["recordAttributeMap"] = (
        capo_entityresolution.types.record_attribute_map_string255._serialize_json(
            value["record_attribute_map"]
        )
    )
    return out


def _redact_sensitive(value: Record) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "record_attribute_map" in value:
        out["record_attribute_map"] = "*** Sensitive Data Redacted ***"
    return out
