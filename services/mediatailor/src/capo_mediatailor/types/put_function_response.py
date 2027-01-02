"""Generated from Smithy shape ``com.amazonaws.mediatailor#PutFunctionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__map_of__string
    import capo_mediatailor.types.__string
    import capo_mediatailor.types.aws_service_request_configuration
    import capo_mediatailor.types.concurrent_executor_configuration
    import capo_mediatailor.types.custom_output_configuration
    import capo_mediatailor.types.dash_node_processor_configuration
    import capo_mediatailor.types.function_type
    import capo_mediatailor.types.hls_tag_processor_configuration
    import capo_mediatailor.types.http_request_configuration
    import capo_mediatailor.types.sequential_executor_configuration
    import capo_mediatailor.types.vast_request_configuration


class PutFunctionResponse(TypedDict, closed=True):
    function_id: "capo_mediatailor.types.__string.__string"
    """<p>The identifier of the function.</p>"""
    function_type: "capo_mediatailor.types.function_type.FunctionType"
    """<p>The type of the function.</p>"""
    description: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>A description of the function.</p>"""
    http_request_configuration: NotRequired[
        "capo_mediatailor.types.http_request_configuration.HttpRequestConfiguration"
    ]
    """<p>The configuration for an <code>HTTP_REQUEST</code> function.</p>"""
    aws_service_request_configuration: NotRequired[
        "capo_mediatailor.types.aws_service_request_configuration.AwsServiceRequestConfiguration"
    ]
    """<p>The configuration for an <code>AWS_SERVICE_REQUEST</code> function. Specifies the target service, target Region, and request parameters.</p>"""
    custom_output_configuration: NotRequired[
        "capo_mediatailor.types.custom_output_configuration.CustomOutputConfiguration"
    ]
    """<p>The configuration for a <code>CUSTOM_OUTPUT</code> function.</p>"""
    concurrent_executor_configuration: NotRequired[
        "capo_mediatailor.types.concurrent_executor_configuration.ConcurrentExecutorConfiguration"
    ]
    """<p>The configuration for a <code>CONCURRENT_EXECUTOR</code> function.</p>"""
    sequential_executor_configuration: NotRequired[
        "capo_mediatailor.types.sequential_executor_configuration.SequentialExecutorConfiguration"
    ]
    """<p>The configuration for a <code>SEQUENTIAL_EXECUTOR</code> function.</p>"""
    vast_request_configuration: NotRequired[
        "capo_mediatailor.types.vast_request_configuration.VastRequestConfiguration"
    ]
    """<p>The configuration for a <code>VAST_REQUEST</code> function.</p>"""
    hls_tag_processor_configuration: NotRequired[
        "capo_mediatailor.types.hls_tag_processor_configuration.HlsTagProcessorConfiguration"
    ]
    """<p>The configuration for an <code>HLS_TAG_PROCESSOR</code> function.</p>"""
    dash_node_processor_configuration: NotRequired[
        "capo_mediatailor.types.dash_node_processor_configuration.DashNodeProcessorConfiguration"
    ]
    """<p>Returns the saved DASH node processor settings after MediaTailor creates or updates the function.</p>"""
    tags: NotRequired["capo_mediatailor.types.__map_of__string.__mapOf__string"]
    """<p>The tags assigned to the function. Tags are key-value pairs that you can associate with Amazon resources to help with organization, access control, and cost tracking. For more information, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/tagging.html">Tagging AWS Elemental MediaTailor Resources</a>.</p>"""
    arn: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the function.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutFunctionResponse:
    out: PutFunctionResponse = {}  # type: ignore[typeddict-item]
    if data.get("FunctionId") is not None:
        out["function_id"] = data["FunctionId"]
    else:
        out["function_id"] = ""
    if data.get("FunctionType") is not None:
        import capo_mediatailor.types.function_type

        out["function_type"] = capo_mediatailor.types.function_type._deserialize_json(
            data["FunctionType"]
        )
    else:
        import typing

        out["function_type"] = typing.cast(
            "capo_mediatailor.types.function_type.FunctionType", ""
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("HttpRequestConfiguration") is not None:
        import capo_mediatailor.types.http_request_configuration

        out["http_request_configuration"] = (
            capo_mediatailor.types.http_request_configuration._deserialize_json(
                data["HttpRequestConfiguration"]
            )
        )
    if data.get("AwsServiceRequestConfiguration") is not None:
        import capo_mediatailor.types.aws_service_request_configuration

        out["aws_service_request_configuration"] = (
            capo_mediatailor.types.aws_service_request_configuration._deserialize_json(
                data["AwsServiceRequestConfiguration"]
            )
        )
    if data.get("CustomOutputConfiguration") is not None:
        import capo_mediatailor.types.custom_output_configuration

        out["custom_output_configuration"] = (
            capo_mediatailor.types.custom_output_configuration._deserialize_json(
                data["CustomOutputConfiguration"]
            )
        )
    if data.get("ConcurrentExecutorConfiguration") is not None:
        import capo_mediatailor.types.concurrent_executor_configuration

        out["concurrent_executor_configuration"] = (
            capo_mediatailor.types.concurrent_executor_configuration._deserialize_json(
                data["ConcurrentExecutorConfiguration"]
            )
        )
    if data.get("SequentialExecutorConfiguration") is not None:
        import capo_mediatailor.types.sequential_executor_configuration

        out["sequential_executor_configuration"] = (
            capo_mediatailor.types.sequential_executor_configuration._deserialize_json(
                data["SequentialExecutorConfiguration"]
            )
        )
    if data.get("VastRequestConfiguration") is not None:
        import capo_mediatailor.types.vast_request_configuration

        out["vast_request_configuration"] = (
            capo_mediatailor.types.vast_request_configuration._deserialize_json(
                data["VastRequestConfiguration"]
            )
        )
    if data.get("HlsTagProcessorConfiguration") is not None:
        import capo_mediatailor.types.hls_tag_processor_configuration

        out["hls_tag_processor_configuration"] = (
            capo_mediatailor.types.hls_tag_processor_configuration._deserialize_json(
                data["HlsTagProcessorConfiguration"]
            )
        )
    if data.get("DashNodeProcessorConfiguration") is not None:
        import capo_mediatailor.types.dash_node_processor_configuration

        out["dash_node_processor_configuration"] = (
            capo_mediatailor.types.dash_node_processor_configuration._deserialize_json(
                data["DashNodeProcessorConfiguration"]
            )
        )
    if data.get("tags") is not None:
        import capo_mediatailor.types.__map_of__string

        out["tags"] = capo_mediatailor.types.__map_of__string._deserialize_json(
            data["tags"]
        )
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
