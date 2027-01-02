"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#PatternConstraint``."""

from typing_extensions import TypedDict


class PatternConstraint(TypedDict, closed=True):
    pattern: "str"
    """The pattern the value must match."""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PatternConstraint:
    out: PatternConstraint = {}  # type: ignore[typeddict-item]
    if data.get("pattern") is not None:
        out["pattern"] = data["pattern"]
    else:
        out["pattern"] = ""
    return out
