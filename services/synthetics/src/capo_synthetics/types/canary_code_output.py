"""Generated from Smithy shape ``com.amazonaws.synthetics#CanaryCodeOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.blueprint_types
    import capo_synthetics.types.dependencies
    import capo_synthetics.types.string


class CanaryCodeOutput(TypedDict, closed=True):
    source_location_arn: NotRequired["capo_synthetics.types.string.String"]
    """<p>The ARN of the Lambda layer where Synthetics stores the canary script code.</p>"""
    handler: NotRequired["capo_synthetics.types.string.String"]
    """<p>The entry point to use for the source code when running the canary.</p> <p>This field is required when you don't specify <code>BlueprintTypes</code> and is not allowed when you specify <code>BlueprintTypes</code>.</p>"""
    blueprint_types: NotRequired["capo_synthetics.types.blueprint_types.BlueprintTypes"]
    """<p> <code>BlueprintTypes</code> is a list of templates that enable simplified canary creation. You can create canaries for common monitoring scenarios by providing only a JSON configuration file instead of writing custom scripts. The only supported value is <code>multi-checks</code>.</p> <p>Multi-checks monitors HTTP/DNS/SSL/TCP endpoints with built-in authentication schemes (Basic, API Key, OAuth, SigV4) and assertion capabilities. When you specify <code>BlueprintTypes</code>, the <code>Handler</code> field cannot be specified since the blueprint provides a pre-defined entry point.</p> <p> <code>BlueprintTypes</code> is supported only on canaries for syn-nodejs-3.0 runtime or later.</p>"""
    dependencies: NotRequired["capo_synthetics.types.dependencies.Dependencies"]
    """<p>A list of dependencies that are used for running this canary. The dependencies are specified as a key-value pair, where the key is the type of dependency and the value is the dependency reference.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CanaryCodeOutput:
    out: CanaryCodeOutput = {}  # type: ignore[typeddict-item]
    if data.get("SourceLocationArn") is not None:
        out["source_location_arn"] = data["SourceLocationArn"]
    if data.get("Handler") is not None:
        out["handler"] = data["Handler"]
    if data.get("BlueprintTypes") is not None:
        import capo_synthetics.types.blueprint_types

        out["blueprint_types"] = (
            capo_synthetics.types.blueprint_types._deserialize_json(
                data["BlueprintTypes"]
            )
        )
    if data.get("Dependencies") is not None:
        import capo_synthetics.types.dependencies

        out["dependencies"] = capo_synthetics.types.dependencies._deserialize_json(
            data["Dependencies"]
        )
    return out
