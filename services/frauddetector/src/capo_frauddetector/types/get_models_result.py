"""Generated from Smithy shape ``com.amazonaws.frauddetector#GetModelsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.model_list
    import capo_frauddetector.types.string


class GetModelsResult(TypedDict, closed=True):
    next_token: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The next page token to be used in subsequent requests.</p>"""
    models: NotRequired["capo_frauddetector.types.model_list.modelList"]
    """<p>The array of models.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetModelsResult:
    out: GetModelsResult = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("models") is not None:
        import capo_frauddetector.types.model_list

        out["models"] = capo_frauddetector.types.model_list._deserialize_aws_json_1_1(
            data["models"]
        )
    return out
