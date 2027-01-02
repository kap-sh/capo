"""Generated from Smithy shape ``com.amazonaws.shield#SummarizedCounter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_shield.types.double
    import capo_shield.types.integer
    import capo_shield.types.string


class SummarizedCounter(TypedDict, closed=True):
    name: NotRequired["capo_shield.types.string.String"]
    """<p>The counter name.</p>"""
    max: "capo_shield.types.double.Double"
    """<p>The maximum value of the counter for a specified time period.</p>"""
    average: "capo_shield.types.double.Double"
    """<p>The average value of the counter for a specified time period.</p>"""
    sum: "capo_shield.types.double.Double"
    """<p>The total of counter values for a specified time period.</p>"""
    n: "capo_shield.types.integer.Integer"
    """<p>The number of counters for a specified time period.</p>"""
    unit: NotRequired["capo_shield.types.string.String"]
    """<p>The unit of the counters.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SummarizedCounter:
    out: SummarizedCounter = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Max") is not None:
        out["max"] = float(data["Max"])
    else:
        out["max"] = 0
    if data.get("Average") is not None:
        out["average"] = float(data["Average"])
    else:
        out["average"] = 0
    if data.get("Sum") is not None:
        out["sum"] = float(data["Sum"])
    else:
        out["sum"] = 0
    if data.get("N") is not None:
        out["n"] = data["N"]
    else:
        out["n"] = 0
    if data.get("Unit") is not None:
        out["unit"] = data["Unit"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SummarizedCounter:
    out: SummarizedCounter = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Max") is not None:
        out["max"] = float(data["Max"])
    else:
        out["max"] = 0
    if data.get("Average") is not None:
        out["average"] = float(data["Average"])
    else:
        out["average"] = 0
    if data.get("Sum") is not None:
        out["sum"] = float(data["Sum"])
    else:
        out["sum"] = 0
    if data.get("N") is not None:
        out["n"] = data["N"]
    else:
        out["n"] = 0
    if data.get("Unit") is not None:
        out["unit"] = data["Unit"]
    return out
