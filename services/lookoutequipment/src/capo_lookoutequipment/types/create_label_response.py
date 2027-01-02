"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#CreateLabelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.label_id


class CreateLabelResponse(TypedDict, closed=True):
    label_id: NotRequired["capo_lookoutequipment.types.label_id.LabelId"]
    """<p> The ID of the label that you have created. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateLabelResponse:
    out: CreateLabelResponse = {}  # type: ignore[typeddict-item]
    if data.get("LabelId") is not None:
        out["label_id"] = data["LabelId"]
    return out
