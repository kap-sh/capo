"""Generated from Smithy shape ``com.amazonaws.acm#Expiration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm.types.time_type


class Expiration(TypedDict, closed=True):
    value: "int"
    """<p>The numeric value of the expiration.</p>"""
    type: "capo_acm.types.time_type.TimeType"
    """<p>The time unit for the expiration value.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Expiration) -> dict:
    out: dict = {}
    out["Value"] = value["value"]
    import capo_acm.types.time_type

    out["Type"] = capo_acm.types.time_type._serialize_aws_json_1_1(value["type"])
    return out
