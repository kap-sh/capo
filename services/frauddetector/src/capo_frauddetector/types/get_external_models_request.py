"""Generated from Smithy shape ``com.amazonaws.frauddetector#GetExternalModelsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.external_models_max_results
    import capo_frauddetector.types.string


class GetExternalModelsRequest(TypedDict, closed=True):
    model_endpoint: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The Amazon SageMaker model endpoint.</p>"""
    next_token: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The next page token for the request.</p>"""
    max_results: NotRequired[
        "capo_frauddetector.types.external_models_max_results.ExternalModelsMaxResults"
    ]
    """<p>The maximum number of objects to return for the request.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetExternalModelsRequest) -> dict:
    out: dict = {}
    if "model_endpoint" in value:
        out["modelEndpoint"] = value["model_endpoint"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
