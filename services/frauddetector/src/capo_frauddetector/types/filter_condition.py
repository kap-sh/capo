"""Generated from Smithy shape ``com.amazonaws.frauddetector#FilterCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.filter_string


class FilterCondition(TypedDict, closed=True):
    value: NotRequired["capo_frauddetector.types.filter_string.filterString"]
    """<p> A statement containing a resource property and a value to specify filter condition. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FilterCondition) -> dict:
    out: dict = {}
    if "value" in value:
        out["value"] = value["value"]
    return out
