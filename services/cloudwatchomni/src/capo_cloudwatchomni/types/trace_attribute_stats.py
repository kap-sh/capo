"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TraceAttributeStats``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.trace_attribute_name
    import capo_cloudwatchomni.types.trace_attribute_value_list


class TraceAttributeStats(TypedDict, closed=True):
    name: "capo_cloudwatchomni.types.trace_attribute_name.TraceAttributeName"
    """The span attribute these values are for."""
    version: "int"
    """The version of the attribute's definition. Two runs' stats are comparable only at equal versions."""
    distinct: "int"
    """The number of distinct values across the cases."""
    values_hash: "str"
    """A SHA-256 hash of the sorted distinct values, one per line, in the form sha256:<64 hex digits>. Equal sets of values have equal hashes, even when values is truncated."""
    values: (
        "capo_cloudwatchomni.types.trace_attribute_value_list.TraceAttributeValueList"
    )
    """The most common values, up to 10, ordered by number of cases (most first) and then by value."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TraceAttributeStats) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.trace_attribute_name

    out["name"] = capo_cloudwatchomni.types.trace_attribute_name.serialize_cbor(
        value["name"]
    )
    out["version"] = value["version"]
    out["distinct"] = value["distinct"]
    out["valuesHash"] = value["values_hash"]
    import capo_cloudwatchomni.types.trace_attribute_value_list

    out["values"] = capo_cloudwatchomni.types.trace_attribute_value_list.serialize_cbor(
        value["values"]
    )
    return out


def deserialize_cbor(data: dict) -> TraceAttributeStats:
    out: TraceAttributeStats = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_cloudwatchomni.types.trace_attribute_name

        out["name"] = capo_cloudwatchomni.types.trace_attribute_name.deserialize_cbor(
            data["name"]
        )
    else:
        import typing

        out["name"] = typing.cast(
            "capo_cloudwatchomni.types.trace_attribute_name.TraceAttributeName", ""
        )
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = 0
    if data.get("distinct") is not None:
        out["distinct"] = data["distinct"]
    else:
        out["distinct"] = 0
    if data.get("valuesHash") is not None:
        out["values_hash"] = data["valuesHash"]
    else:
        out["values_hash"] = ""
    if data.get("values") is not None:
        import capo_cloudwatchomni.types.trace_attribute_value_list

        out["values"] = (
            capo_cloudwatchomni.types.trace_attribute_value_list.deserialize_cbor(
                data["values"]
            )
        )
    else:
        out["values"] = []
    return out
