"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#Amendment``."""

from typing_extensions import TypedDict


class Amendment(TypedDict, closed=True):
    field_path: "str"
    """<p>The JSON path or field identifier specifying which field in the benefit application to modify.</p>"""
    new_value: "str"
    """<p>The new value to set for the specified field in the benefit application.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Amendment) -> dict:
    out: dict = {}
    out["FieldPath"] = value["field_path"]
    out["NewValue"] = value["new_value"]
    return out
