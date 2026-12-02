"""Generated from Smithy shape ``com.amazonaws.cloudextensions#SemanticError``."""

from typing_extensions import NotRequired, TypedDict


class SemanticError(TypedDict, closed=True):
    problem: "str"
    """An uppercase code naming the problem, such as `UNKNOWN_CAPABILITY` or `REQUIRES_EXACTLY_ONE_MEMBER`."""
    item: NotRequired["str"]
    """The field or item the problem applies to, such as `approve` or `nextToken`."""
    value: NotRequired["str"]
    """The value that caused the problem, when there is one."""


# --- restJson1 ser/de ---
def serialize_json(value: SemanticError) -> dict:
    out: dict = {}
    out["problem"] = value["problem"]
    if "item" in value:
        out["item"] = value["item"]
    if "value" in value:
        out["value"] = value["value"]
    return out


def deserialize_json(data: dict) -> SemanticError:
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
