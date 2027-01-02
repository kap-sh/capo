"""Generated from Smithy shape ``com.amazonaws.wafv2#SingleQueryArgument``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.field_to_match_data


class SingleQueryArgument(TypedDict, closed=True):
    name: "capo_wafv2.types.field_to_match_data.FieldToMatchData"
    """<p>The name of the query argument to inspect.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SingleQueryArgument) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> SingleQueryArgument:
    out: SingleQueryArgument = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    return out
