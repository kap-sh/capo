"""Generated from Smithy shape ``com.amazonaws.frauddetector#GetLabelsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.label_list
    import capo_frauddetector.types.string


class GetLabelsResult(TypedDict, closed=True):
    labels: NotRequired["capo_frauddetector.types.label_list.labelList"]
    """<p>An array of labels.</p>"""
    next_token: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The next page token.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetLabelsResult:
    out: GetLabelsResult = {}  # type: ignore[typeddict-item]
    if data.get("labels") is not None:
        import capo_frauddetector.types.label_list

        out["labels"] = capo_frauddetector.types.label_list._deserialize_aws_json_1_1(
            data["labels"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
