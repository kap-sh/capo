"""Generated from Smithy shape ``com.amazonaws.comprehend#ListEntityRecognizerSummariesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.entity_recognizer_summaries_list
    import capo_comprehend.types.string


class ListEntityRecognizerSummariesResponse(TypedDict, closed=True):
    entity_recognizer_summaries_list: NotRequired[
        "capo_comprehend.types.entity_recognizer_summaries_list.EntityRecognizerSummariesList"
    ]
    """<p>The list entity recognizer summaries.</p>"""
    next_token: NotRequired["capo_comprehend.types.string.String"]
    """<p>Identifies the next page of results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListEntityRecognizerSummariesResponse:
    out: ListEntityRecognizerSummariesResponse = {}  # type: ignore[typeddict-item]
    if data.get("EntityRecognizerSummariesList") is not None:
        import capo_comprehend.types.entity_recognizer_summaries_list

        out["entity_recognizer_summaries_list"] = (
            capo_comprehend.types.entity_recognizer_summaries_list._deserialize_aws_json_1_1(
                data["EntityRecognizerSummariesList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListEntityRecognizerSummariesResponse:
    out: ListEntityRecognizerSummariesResponse = {}  # type: ignore[typeddict-item]
    if data.get("EntityRecognizerSummariesList") is not None:
        import capo_comprehend.types.entity_recognizer_summaries_list

        out["entity_recognizer_summaries_list"] = (
            capo_comprehend.types.entity_recognizer_summaries_list._deserialize_cbor(
                data["EntityRecognizerSummariesList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
