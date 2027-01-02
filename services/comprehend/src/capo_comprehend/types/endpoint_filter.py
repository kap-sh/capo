"""Generated from Smithy shape ``com.amazonaws.comprehend#EndpointFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.comprehend_model_arn
    import capo_comprehend.types.endpoint_status
    import capo_comprehend.types.timestamp


class EndpointFilter(TypedDict, closed=True):
    model_arn: NotRequired[
        "capo_comprehend.types.comprehend_model_arn.ComprehendModelArn"
    ]
    """<p>The Amazon Resource Number (ARN) of the model to which the endpoint is attached.</p>"""
    status: NotRequired["capo_comprehend.types.endpoint_status.EndpointStatus"]
    """<p>Specifies the status of the endpoint being returned. Possible values are: Creating, Ready, Updating, Deleting, Failed.</p>"""
    creation_time_before: NotRequired["capo_comprehend.types.timestamp.Timestamp"]
    """<p>Specifies a date before which the returned endpoint or endpoints were created.</p>"""
    creation_time_after: NotRequired["capo_comprehend.types.timestamp.Timestamp"]
    """<p>Specifies a date after which the returned endpoint or endpoints were created.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EndpointFilter) -> dict:
    out: dict = {}
    if "model_arn" in value:
        out["ModelArn"] = value["model_arn"]
    if "status" in value:
        import capo_comprehend.types.endpoint_status

        out["Status"] = capo_comprehend.types.endpoint_status._serialize_aws_json_1_1(
            value["status"]
        )
    if "creation_time_before" in value:
        import capo_comprehend.types.timestamp

        out["CreationTimeBefore"] = (
            capo_comprehend.types.timestamp._serialize_aws_json_1_1(
                value["creation_time_before"]
            )
        )
    if "creation_time_after" in value:
        import capo_comprehend.types.timestamp

        out["CreationTimeAfter"] = (
            capo_comprehend.types.timestamp._serialize_aws_json_1_1(
                value["creation_time_after"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EndpointFilter) -> dict:
    out: dict = {}
    if "model_arn" in value:
        out["ModelArn"] = value["model_arn"]
    if "status" in value:
        import capo_comprehend.types.endpoint_status

        out["Status"] = capo_comprehend.types.endpoint_status._serialize_cbor(
            value["status"]
        )
    if "creation_time_before" in value:
        import capo_comprehend.types.timestamp

        out["CreationTimeBefore"] = capo_comprehend.types.timestamp._serialize_cbor(
            value["creation_time_before"]
        )
    if "creation_time_after" in value:
        import capo_comprehend.types.timestamp

        out["CreationTimeAfter"] = capo_comprehend.types.timestamp._serialize_cbor(
            value["creation_time_after"]
        )
    return out
