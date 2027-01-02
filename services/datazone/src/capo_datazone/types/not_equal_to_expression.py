"""Generated from Smithy shape ``com.amazonaws.datazone#NotEqualToExpression``."""

from typing_extensions import TypedDict


class NotEqualToExpression(TypedDict, closed=True):
    column_name: "str"
    """<p>The name of the column.</p>"""
    value: "str"
    """<p>The value that might not be equal to the expression.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NotEqualToExpression) -> dict:
    out: dict = {}
    out["columnName"] = value["column_name"]
    out["value"] = value["value"]
    return out


def _deserialize_json(data: dict) -> NotEqualToExpression:
    out: NotEqualToExpression = {}  # type: ignore[typeddict-item]
    if data.get("columnName") is not None:
        out["column_name"] = data["columnName"]
    else:
        out["column_name"] = ""
    if data.get("value") is not None:
        out["value"] = data["value"]
    else:
        out["value"] = ""
    return out
