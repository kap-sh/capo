"""Generated from Smithy shape ``com.amazonaws.iot#CommandParameterValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.binary_parameter_value
    import capo_iot.types.boolean_parameter_value
    import capo_iot.types.double_parameter_value
    import capo_iot.types.integer_parameter_value
    import capo_iot.types.long_parameter_value
    import capo_iot.types.string_parameter_value
    import capo_iot.types.unsigned_long_parameter_value


class CommandParameterValue(TypedDict, closed=True):
    s: NotRequired["capo_iot.types.string_parameter_value.StringParameterValue"]
    """<p>An attribute of type String. For example:</p> <p> <code>"S": "Hello"</code> </p>"""
    b: NotRequired["capo_iot.types.boolean_parameter_value.BooleanParameterValue"]
    """<p>An attribute of type Boolean. For example:</p> <p> <code>"BOOL": true</code> </p>"""
    i: NotRequired["capo_iot.types.integer_parameter_value.IntegerParameterValue"]
    """<p>An attribute of type Integer (Thirty-Two Bits).</p>"""
    l: NotRequired["capo_iot.types.long_parameter_value.LongParameterValue"]
    """<p>An attribute of type Long.</p>"""
    d: NotRequired["capo_iot.types.double_parameter_value.DoubleParameterValue"]
    """<p>An attribute of type Double (Sixty-Four Bits).</p>"""
    bin: NotRequired["capo_iot.types.binary_parameter_value.BinaryParameterValue"]
    """<p>An attribute of type Binary. For example:</p> <p> <code>"B": "dGhpcyB0ZXh0IGlzIGJhc2U2NC1lbmNvZGVk"</code> </p>"""
    ul: NotRequired[
        "capo_iot.types.unsigned_long_parameter_value.UnsignedLongParameterValue"
    ]
    """<p>An attribute of type unsigned long.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CommandParameterValue) -> dict:
    out: dict = {}
    if "s" in value:
        out["S"] = value["s"]
    if "b" in value:
        out["B"] = value["b"]
    if "i" in value:
        out["I"] = value["i"]
    if "l" in value:
        out["L"] = value["l"]
    if "d" in value:
        out["D"] = (
            "NaN"
            if value["d"] != value["d"]
            else "Infinity"
            if value["d"] == float("inf")
            else "-Infinity"
            if value["d"] == float("-inf")
            else value["d"]
        )
    if "bin" in value:
        import capo_iot.types.binary_parameter_value

        out["BIN"] = capo_iot.types.binary_parameter_value._serialize_json(value["bin"])
    if "ul" in value:
        out["UL"] = value["ul"]
    return out


def _deserialize_json(data: dict) -> CommandParameterValue:
    out: CommandParameterValue = {}  # type: ignore[typeddict-item]
    if data.get("S") is not None:
        out["s"] = data["S"]
    if data.get("B") is not None:
        out["b"] = data["B"]
    if data.get("I") is not None:
        out["i"] = data["I"]
    if data.get("L") is not None:
        out["l"] = data["L"]
    if data.get("D") is not None:
        out["d"] = float(data["D"])
    if data.get("BIN") is not None:
        import capo_iot.types.binary_parameter_value

        out["bin"] = capo_iot.types.binary_parameter_value._deserialize_json(
            data["BIN"]
        )
    if data.get("UL") is not None:
        out["ul"] = data["UL"]
    return out
