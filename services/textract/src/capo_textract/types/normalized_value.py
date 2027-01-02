"""Generated from Smithy shape ``com.amazonaws.textract#NormalizedValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.string
    import capo_textract.types.value_type


class NormalizedValue(TypedDict, closed=True):
    value: NotRequired["capo_textract.types.string.String"]
    """<p>The value of the date, written as Year-Month-DayTHour:Minute:Second.</p>"""
    value_type: NotRequired["capo_textract.types.value_type.ValueType"]
    """<p>The normalized type of the value detected. In this case, DATE.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> NormalizedValue:
    out: NormalizedValue = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    if data.get("ValueType") is not None:
        import capo_textract.types.value_type

        out["value_type"] = capo_textract.types.value_type._deserialize_aws_json_1_1(
            data["ValueType"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> NormalizedValue:
    out: NormalizedValue = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    if data.get("ValueType") is not None:
        import capo_textract.types.value_type

        out["value_type"] = capo_textract.types.value_type._deserialize_cbor(
            data["ValueType"]
        )
    return out
