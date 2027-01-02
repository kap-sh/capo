"""Generated from Smithy shape ``com.amazonaws.iot#MetricValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.cidrs
    import capo_iot.types.number
    import capo_iot.types.number_list
    import capo_iot.types.ports
    import capo_iot.types.string_list
    import capo_iot.types.unsigned_long


class MetricValue(TypedDict, closed=True):
    count: NotRequired["capo_iot.types.unsigned_long.UnsignedLong"]
    """<p>If the <code>comparisonOperator</code> calls for a numeric value, use this to specify that numeric value to be compared with the <code>metric</code>.</p>"""
    cidrs: NotRequired["capo_iot.types.cidrs.Cidrs"]
    """<p>If the <code>comparisonOperator</code> calls for a set of CIDRs, use this to specify that set to be compared with the <code>metric</code>.</p>"""
    ports: NotRequired["capo_iot.types.ports.Ports"]
    """<p>If the <code>comparisonOperator</code> calls for a set of ports, use this to specify that set to be compared with the <code>metric</code>.</p>"""
    number: NotRequired["capo_iot.types.number.Number"]
    """<p> The numeral value of a metric. </p>"""
    numbers: NotRequired["capo_iot.types.number_list.NumberList"]
    """<p> The numeral values of a metric. </p>"""
    strings: NotRequired["capo_iot.types.string_list.StringList"]
    """<p> The string values of a metric. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MetricValue) -> dict:
    out: dict = {}
    if "count" in value:
        out["count"] = value["count"]
    if "cidrs" in value:
        import capo_iot.types.cidrs

        out["cidrs"] = capo_iot.types.cidrs._serialize_json(value["cidrs"])
    if "ports" in value:
        import capo_iot.types.ports

        out["ports"] = capo_iot.types.ports._serialize_json(value["ports"])
    if "number" in value:
        out["number"] = (
            "NaN"
            if value["number"] != value["number"]
            else "Infinity"
            if value["number"] == float("inf")
            else "-Infinity"
            if value["number"] == float("-inf")
            else value["number"]
        )
    if "numbers" in value:
        import capo_iot.types.number_list

        out["numbers"] = capo_iot.types.number_list._serialize_json(value["numbers"])
    if "strings" in value:
        import capo_iot.types.string_list

        out["strings"] = capo_iot.types.string_list._serialize_json(value["strings"])
    return out


def _deserialize_json(data: dict) -> MetricValue:
    out: MetricValue = {}  # type: ignore[typeddict-item]
    if data.get("count") is not None:
        out["count"] = data["count"]
    if data.get("cidrs") is not None:
        import capo_iot.types.cidrs

        out["cidrs"] = capo_iot.types.cidrs._deserialize_json(data["cidrs"])
    if data.get("ports") is not None:
        import capo_iot.types.ports

        out["ports"] = capo_iot.types.ports._deserialize_json(data["ports"])
    if data.get("number") is not None:
        out["number"] = float(data["number"])
    if data.get("numbers") is not None:
        import capo_iot.types.number_list

        out["numbers"] = capo_iot.types.number_list._deserialize_json(data["numbers"])
    if data.get("strings") is not None:
        import capo_iot.types.string_list

        out["strings"] = capo_iot.types.string_list._deserialize_json(data["strings"])
    return out
