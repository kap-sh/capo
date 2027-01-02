"""Generated from Smithy shape ``com.amazonaws.inspector#SeverityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.severity

SeverityList: TypeAlias = list["capo_inspector.types.severity.Severity"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SeverityList) -> list:
    import capo_inspector.types.severity

    out: list = []
    for item in value:
        out.append(capo_inspector.types.severity._serialize_aws_json_1_1(item))
    return out
