"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#LabelNameCondition``."""

from typing_extensions import NotRequired, TypedDict


class LabelNameCondition(TypedDict, closed=True):
    label_name: NotRequired["str"]
    """<p> The label name to match, supporting alphanumeric characters, underscores, hyphens, colons, and periods. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LabelNameCondition) -> dict:
    out: dict = {}
    if "label_name" in value:
        out["LabelName"] = value["label_name"]
    return out


def _deserialize_json(data: dict) -> LabelNameCondition:
    out: LabelNameCondition = {}  # type: ignore[typeddict-item]
    if data.get("LabelName") is not None:
        out["label_name"] = data["LabelName"]
    return out
