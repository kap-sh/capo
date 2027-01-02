"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#ListModelsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.dataset_name
    import capo_lookoutequipment.types.max_results
    import capo_lookoutequipment.types.model_name
    import capo_lookoutequipment.types.model_status
    import capo_lookoutequipment.types.next_token


class ListModelsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_lookoutequipment.types.next_token.NextToken"]
    """<p> An opaque pagination token indicating where to continue the listing of machine learning models. </p>"""
    max_results: NotRequired["capo_lookoutequipment.types.max_results.MaxResults"]
    """<p> Specifies the maximum number of machine learning models to list. </p>"""
    status: NotRequired["capo_lookoutequipment.types.model_status.ModelStatus"]
    """<p>The status of the machine learning model. </p>"""
    model_name_begins_with: NotRequired[
        "capo_lookoutequipment.types.model_name.ModelName"
    ]
    """<p>The beginning of the name of the machine learning models being listed. </p>"""
    dataset_name_begins_with: NotRequired[
        "capo_lookoutequipment.types.dataset_name.DatasetName"
    ]
    """<p>The beginning of the name of the dataset of the machine learning models to be listed. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListModelsRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "status" in value:
        import capo_lookoutequipment.types.model_status

        out["Status"] = (
            capo_lookoutequipment.types.model_status._serialize_aws_json_1_0(
                value["status"]
            )
        )
    if "model_name_begins_with" in value:
        out["ModelNameBeginsWith"] = value["model_name_begins_with"]
    if "dataset_name_begins_with" in value:
        out["DatasetNameBeginsWith"] = value["dataset_name_begins_with"]
    return out
