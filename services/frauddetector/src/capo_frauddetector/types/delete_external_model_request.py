"""Generated from Smithy shape ``com.amazonaws.frauddetector#DeleteExternalModelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.sage_maker_endpoint_identifier


class DeleteExternalModelRequest(TypedDict, closed=True):
    model_endpoint: "capo_frauddetector.types.sage_maker_endpoint_identifier.sageMakerEndpointIdentifier"
    """<p>The endpoint of the Amazon Sagemaker model to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteExternalModelRequest) -> dict:
    out: dict = {}
    out["modelEndpoint"] = value["model_endpoint"]
    return out
