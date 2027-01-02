"""Generated from Smithy shape ``com.amazonaws.frauddetector#DescribeModelVersionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.model_version_detail_list
    import capo_frauddetector.types.string


class DescribeModelVersionsResult(TypedDict, closed=True):
    model_version_details: NotRequired[
        "capo_frauddetector.types.model_version_detail_list.modelVersionDetailList"
    ]
    """<p>The model version details.</p>"""
    next_token: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The next token.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeModelVersionsResult:
    out: DescribeModelVersionsResult = {}  # type: ignore[typeddict-item]
    if data.get("modelVersionDetails") is not None:
        import capo_frauddetector.types.model_version_detail_list

        out["model_version_details"] = (
            capo_frauddetector.types.model_version_detail_list._deserialize_aws_json_1_1(
                data["modelVersionDetails"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
