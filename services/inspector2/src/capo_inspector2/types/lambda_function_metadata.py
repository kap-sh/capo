"""Generated from Smithy shape ``com.amazonaws.inspector2#LambdaFunctionMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.lambda_layer_list
    import capo_inspector2.types.runtime
    import capo_inspector2.types.tag_map


class LambdaFunctionMetadata(TypedDict, closed=True):
    function_tags: NotRequired["capo_inspector2.types.tag_map.TagMap"]
    """<p>The resource tags on an Amazon Web Services Lambda function.</p>"""
    layers: NotRequired["capo_inspector2.types.lambda_layer_list.LambdaLayerList"]
    """<p>The layers for an Amazon Web Services Lambda function. A Lambda function can have up to five layers.</p>"""
    function_name: NotRequired["str"]
    """<p>The name of a function.</p>"""
    runtime: NotRequired["capo_inspector2.types.runtime.Runtime"]
    """<p>An Amazon Web Services Lambda function's runtime.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LambdaFunctionMetadata:
    out: LambdaFunctionMetadata = {}  # type: ignore[typeddict-item]
    if data.get("functionTags") is not None:
        import capo_inspector2.types.tag_map

        out["function_tags"] = capo_inspector2.types.tag_map._deserialize_json(
            data["functionTags"]
        )
    if data.get("layers") is not None:
        import capo_inspector2.types.lambda_layer_list

        out["layers"] = capo_inspector2.types.lambda_layer_list._deserialize_json(
            data["layers"]
        )
    if data.get("functionName") is not None:
        out["function_name"] = data["functionName"]
    if data.get("runtime") is not None:
        out["runtime"] = data["runtime"]
    return out
