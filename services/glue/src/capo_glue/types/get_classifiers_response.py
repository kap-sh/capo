"""Generated from Smithy shape ``com.amazonaws.glue#GetClassifiersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.classifier_list
    import capo_glue.types.token


class GetClassifiersResponse(TypedDict, closed=True):
    classifiers: NotRequired["capo_glue.types.classifier_list.ClassifierList"]
    """<p>The requested list of classifier objects.</p>"""
    next_token: NotRequired["capo_glue.types.token.Token"]
    """<p>A continuation token.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetClassifiersResponse:
    out: GetClassifiersResponse = {}  # type: ignore[typeddict-item]
    if data.get("Classifiers") is not None:
        import capo_glue.types.classifier_list

        out["classifiers"] = capo_glue.types.classifier_list._deserialize_aws_json_1_1(
            data["Classifiers"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
