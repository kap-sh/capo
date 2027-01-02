"""Generated from Smithy shape ``com.amazonaws.iot#UpdateDimensionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.dimension_arn
    import capo_iot.types.dimension_name
    import capo_iot.types.dimension_string_values
    import capo_iot.types.dimension_type
    import capo_iot.types.timestamp


class UpdateDimensionResponse(TypedDict, closed=True):
    name: NotRequired["capo_iot.types.dimension_name.DimensionName"]
    """<p>A unique identifier for the dimension.</p>"""
    arn: NotRequired["capo_iot.types.dimension_arn.DimensionArn"]
    """<p>The Amazon Resource Name (ARN)of the created dimension.</p>"""
    type: NotRequired["capo_iot.types.dimension_type.DimensionType"]
    """<p>The type of the dimension.</p>"""
    string_values: NotRequired[
        "capo_iot.types.dimension_string_values.DimensionStringValues"
    ]
    """<p>The value or list of values used to scope the dimension. For example, for topic filters, this is the pattern used to match the MQTT topic name.</p>"""
    creation_date: NotRequired["capo_iot.types.timestamp.Timestamp"]
    """<p>The date and time, in milliseconds since epoch, when the dimension was initially created.</p>"""
    last_modified_date: NotRequired["capo_iot.types.timestamp.Timestamp"]
    """<p>The date and time, in milliseconds since epoch, when the dimension was most recently updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateDimensionResponse:
    out: UpdateDimensionResponse = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("type") is not None:
        import capo_iot.types.dimension_type

        out["type"] = capo_iot.types.dimension_type._deserialize_json(data["type"])
    if data.get("stringValues") is not None:
        import capo_iot.types.dimension_string_values

        out["string_values"] = capo_iot.types.dimension_string_values._deserialize_json(
            data["stringValues"]
        )
    if data.get("creationDate") is not None:
        import capo_iot.types.timestamp

        out["creation_date"] = capo_iot.types.timestamp._deserialize_json(
            data["creationDate"]
        )
    if data.get("lastModifiedDate") is not None:
        import capo_iot.types.timestamp

        out["last_modified_date"] = capo_iot.types.timestamp._deserialize_json(
            data["lastModifiedDate"]
        )
    return out
