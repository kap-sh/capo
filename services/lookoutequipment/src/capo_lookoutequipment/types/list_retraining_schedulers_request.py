"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#ListRetrainingSchedulersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.max_results
    import capo_lookoutequipment.types.model_name
    import capo_lookoutequipment.types.next_token
    import capo_lookoutequipment.types.retraining_scheduler_status


class ListRetrainingSchedulersRequest(TypedDict, closed=True):
    model_name_begins_with: NotRequired[
        "capo_lookoutequipment.types.model_name.ModelName"
    ]
    """<p>Specify this field to only list retraining schedulers whose machine learning models begin with the value you specify. </p>"""
    status: NotRequired[
        "capo_lookoutequipment.types.retraining_scheduler_status.RetrainingSchedulerStatus"
    ]
    """<p>Specify this field to only list retraining schedulers whose status matches the value you specify. </p>"""
    next_token: NotRequired["capo_lookoutequipment.types.next_token.NextToken"]
    """<p>If the number of results exceeds the maximum, a pagination token is returned. Use the token in the request to show the next page of retraining schedulers.</p>"""
    max_results: NotRequired["capo_lookoutequipment.types.max_results.MaxResults"]
    """<p>Specifies the maximum number of retraining schedulers to list. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListRetrainingSchedulersRequest) -> dict:
    out: dict = {}
    if "model_name_begins_with" in value:
        out["ModelNameBeginsWith"] = value["model_name_begins_with"]
    if "status" in value:
        import capo_lookoutequipment.types.retraining_scheduler_status

        out["Status"] = (
            capo_lookoutequipment.types.retraining_scheduler_status._serialize_aws_json_1_0(
                value["status"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
