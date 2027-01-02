"""Generated from Smithy shape ``com.amazonaws.wafv2#LabelSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.label_name


class LabelSummary(TypedDict, closed=True):
    name: NotRequired["capo_wafv2.types.label_name.LabelName"]
    """<p>An individual label specification.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LabelSummary:
    out: LabelSummary = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
