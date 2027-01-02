"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#TypeConstraint``."""

from typing_extensions import TypedDict


class TypeConstraint(TypedDict, closed=True):
    expected: "str"
    """The Smithy type the value must have, such as integer or timestamp."""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TypeConstraint:
    out: TypeConstraint = {}  # type: ignore[typeddict-item]
    if data.get("expected") is not None:
        out["expected"] = data["expected"]
    else:
        out["expected"] = ""
    return out
