"""Generated from Smithy shape ``com.amazonaws.lambda#ListLayerVersionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.architecture
    import capo_lambda.types.layer_name_or_arn
    import capo_lambda.types.max_layer_list_items
    import capo_lambda.types.runtime
    import capo_lambda.types.string


class ListLayerVersionsRequest(TypedDict, closed=True):
    compatible_architecture: NotRequired["capo_lambda.types.architecture.Architecture"]
    """<p>The compatible <a href="https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html">instruction set architecture</a>.</p>"""
    compatible_runtime: NotRequired["capo_lambda.types.runtime.Runtime"]
    """<p>A runtime identifier.</p> <p>The following list includes deprecated runtimes. For more information, see <a href="https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtime-deprecation-levels">Runtime use after deprecation</a>.</p> <p>For a list of all currently supported runtimes, see <a href="https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-supported">Supported runtimes</a>.</p>"""
    layer_name: "capo_lambda.types.layer_name_or_arn.LayerNameOrArn"
    """<p>The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length.</p>"""
    marker: NotRequired["capo_lambda.types.string.String"]
    """<p>A pagination token returned by a previous call.</p>"""
    max_items: NotRequired["capo_lambda.types.max_layer_list_items.MaxLayerListItems"]
    """<p>The maximum number of versions to return.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListLayerVersionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListLayerVersionsRequest:
    out: ListLayerVersionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("CompatibleArchitecture") is not None:
        import capo_lambda.types.architecture

        out["compatible_architecture"] = (
            capo_lambda.types.architecture.deserialize_json(
                data["CompatibleArchitecture"]
            )
        )
    if data.get("CompatibleRuntime") is not None:
        import capo_lambda.types.runtime

        out["compatible_runtime"] = capo_lambda.types.runtime.deserialize_json(
            data["CompatibleRuntime"]
        )
    if data.get("LayerName") is not None:
        out["layer_name"] = data["LayerName"]
    else:
        out["layer_name"] = ""
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    if data.get("MaxItems") is not None:
        out["max_items"] = data["MaxItems"]
    return out
