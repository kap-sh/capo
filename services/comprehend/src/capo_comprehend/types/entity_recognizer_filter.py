"""Generated from Smithy shape ``com.amazonaws.comprehend#EntityRecognizerFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.comprehend_arn_name
    import capo_comprehend.types.model_status
    import capo_comprehend.types.timestamp


class EntityRecognizerFilter(TypedDict, closed=True):
    status: NotRequired["capo_comprehend.types.model_status.ModelStatus"]
    """<p>The status of an entity recognizer.</p>"""
    recognizer_name: NotRequired[
        "capo_comprehend.types.comprehend_arn_name.ComprehendArnName"
    ]
    """<p>The name that you assigned the entity recognizer.</p>"""
    submit_time_before: NotRequired["capo_comprehend.types.timestamp.Timestamp"]
    """<p>Filters the list of entities based on the time that the list was submitted for processing. Returns only jobs submitted before the specified time. Jobs are returned in descending order, newest to oldest.</p>"""
    submit_time_after: NotRequired["capo_comprehend.types.timestamp.Timestamp"]
    """<p>Filters the list of entities based on the time that the list was submitted for processing. Returns only jobs submitted after the specified time. Jobs are returned in ascending order, oldest to newest.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EntityRecognizerFilter) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_comprehend.types.model_status

        out["Status"] = capo_comprehend.types.model_status._serialize_aws_json_1_1(
            value["status"]
        )
    if "recognizer_name" in value:
        out["RecognizerName"] = value["recognizer_name"]
    if "submit_time_before" in value:
        import capo_comprehend.types.timestamp

        out["SubmitTimeBefore"] = (
            capo_comprehend.types.timestamp._serialize_aws_json_1_1(
                value["submit_time_before"]
            )
        )
    if "submit_time_after" in value:
        import capo_comprehend.types.timestamp

        out["SubmitTimeAfter"] = (
            capo_comprehend.types.timestamp._serialize_aws_json_1_1(
                value["submit_time_after"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EntityRecognizerFilter) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_comprehend.types.model_status

        out["Status"] = capo_comprehend.types.model_status._serialize_cbor(
            value["status"]
        )
    if "recognizer_name" in value:
        out["RecognizerName"] = value["recognizer_name"]
    if "submit_time_before" in value:
        import capo_comprehend.types.timestamp

        out["SubmitTimeBefore"] = capo_comprehend.types.timestamp._serialize_cbor(
            value["submit_time_before"]
        )
    if "submit_time_after" in value:
        import capo_comprehend.types.timestamp

        out["SubmitTimeAfter"] = capo_comprehend.types.timestamp._serialize_cbor(
            value["submit_time_after"]
        )
    return out
