"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#SemanticError``."""

from typing_extensions import NotRequired, TypedDict


class SemanticError(TypedDict, closed=True):
    problem: "str"
    """An UPPER_SNAKE code for what was wrong."""
    item: NotRequired["str"]
    """The member or item the problem concerns."""
    value: NotRequired["str"]
    """The value the problem concerns."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SemanticError) -> dict:
    out: dict = {}
    out["problem"] = value["problem"]
    if "item" in value:
        out["item"] = value["item"]
    if "value" in value:
        out["value"] = value["value"]
    return out


def deserialize_aws_json_1_1(data: dict) -> SemanticError:
    out: SemanticError = {}  # type: ignore[typeddict-item]
    if data.get("problem") is not None:
        out["problem"] = data["problem"]
    else:
        out["problem"] = ""
    if data.get("item") is not None:
        out["item"] = data["item"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out
