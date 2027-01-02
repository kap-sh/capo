"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#SelectOptionDescription``."""

from typing_extensions import NotRequired, TypedDict


class SelectOptionDescription(TypedDict, closed=True):
    option: "str"
    """<p>The value of the option.</p>"""
    title: NotRequired["str"]
    """<p>The title of the select option.</p>"""
    description: NotRequired["str"]
    """<p>A description of the option meaning.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> SelectOptionDescription:
    out: SelectOptionDescription = {}  # type: ignore[typeddict-item]
    if data.get("Option") is not None:
        out["option"] = data["Option"]
    else:
        out["option"] = ""
    if data.get("Title") is not None:
        out["title"] = data["Title"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out
