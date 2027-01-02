"""Generated from Smithy shape ``com.amazonaws.sagemaker#SageMakerEndpointSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.string


class SageMakerEndpointSource(TypedDict, closed=True):
    endpoint_name: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The name of the endpoint.</p>"""
    variant_name: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The name of the production variant on the endpoint.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SageMakerEndpointSource) -> dict:
    out: dict = {}
    if "endpoint_name" in value:
        out["EndpointName"] = value["endpoint_name"]
    if "variant_name" in value:
        out["VariantName"] = value["variant_name"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> SageMakerEndpointSource:
    out: SageMakerEndpointSource = {}  # type: ignore[typeddict-item]
    if data.get("EndpointName") is not None:
        out["endpoint_name"] = data["EndpointName"]
    if data.get("VariantName") is not None:
        out["variant_name"] = data["VariantName"]
    return out
