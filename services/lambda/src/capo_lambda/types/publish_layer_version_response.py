"""Generated from Smithy shape ``com.amazonaws.lambda#PublishLayerVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.compatible_architectures
    import capo_lambda.types.compatible_runtimes
    import capo_lambda.types.description
    import capo_lambda.types.layer_arn
    import capo_lambda.types.layer_version_arn
    import capo_lambda.types.layer_version_content_output
    import capo_lambda.types.layer_version_number
    import capo_lambda.types.license_info
    import capo_lambda.types.timestamp


class PublishLayerVersionResponse(TypedDict, closed=True):
    content: NotRequired[
        "capo_lambda.types.layer_version_content_output.LayerVersionContentOutput"
    ]
    """<p>Details about the layer version.</p>"""
    layer_arn: NotRequired["capo_lambda.types.layer_arn.LayerArn"]
    """<p>The ARN of the layer.</p>"""
    layer_version_arn: NotRequired[
        "capo_lambda.types.layer_version_arn.LayerVersionArn"
    ]
    """<p>The ARN of the layer version.</p>"""
    description: NotRequired["capo_lambda.types.description.Description"]
    """<p>The description of the version.</p>"""
    created_date: NotRequired["capo_lambda.types.timestamp.Timestamp"]
    """<p>The date that the layer version was created, in <a href="https://www.w3.org/TR/NOTE-datetime">ISO-8601 format</a> (YYYY-MM-DDThh:mm:ss.sTZD).</p>"""
    version: "capo_lambda.types.layer_version_number.LayerVersionNumber"
    """<p>The version number.</p>"""
    compatible_architectures: NotRequired[
        "capo_lambda.types.compatible_architectures.CompatibleArchitectures"
    ]
    """<p>A list of compatible <a href="https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html">instruction set architectures</a>.</p>"""
    compatible_runtimes: NotRequired[
        "capo_lambda.types.compatible_runtimes.CompatibleRuntimes"
    ]
    """<p>The layer's compatible runtimes.</p> <p>The following list includes deprecated runtimes. For more information, see <a href="https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtime-deprecation-levels">Runtime use after deprecation</a>.</p> <p>For a list of all currently supported runtimes, see <a href="https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-supported">Supported runtimes</a>.</p>"""
    license_info: NotRequired["capo_lambda.types.license_info.LicenseInfo"]
    """<p>The layer's software license.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PublishLayerVersionResponse:
    out: PublishLayerVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Content") is not None:
        import capo_lambda.types.layer_version_content_output

        out["content"] = (
            capo_lambda.types.layer_version_content_output._deserialize_json(
                data["Content"]
            )
        )
    if data.get("LayerArn") is not None:
        out["layer_arn"] = data["LayerArn"]
    if data.get("LayerVersionArn") is not None:
        out["layer_version_arn"] = data["LayerVersionArn"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("CreatedDate") is not None:
        out["created_date"] = data["CreatedDate"]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    else:
        out["version"] = 0
    if data.get("CompatibleArchitectures") is not None:
        import capo_lambda.types.compatible_architectures

        out["compatible_architectures"] = (
            capo_lambda.types.compatible_architectures._deserialize_json(
                data["CompatibleArchitectures"]
            )
        )
    if data.get("CompatibleRuntimes") is not None:
        import capo_lambda.types.compatible_runtimes

        out["compatible_runtimes"] = (
            capo_lambda.types.compatible_runtimes._deserialize_json(
                data["CompatibleRuntimes"]
            )
        )
    if data.get("LicenseInfo") is not None:
        out["license_info"] = data["LicenseInfo"]
    return out
