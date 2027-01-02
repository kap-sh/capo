"""Generated from Smithy shape ``com.amazonaws.lambda#PublishLayerVersionRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.compatible_architectures
    import capo_lambda.types.compatible_runtimes
    import capo_lambda.types.description
    import capo_lambda.types.layer_name_or_arn
    import capo_lambda.types.layer_version_content_input
    import capo_lambda.types.license_info


class PublishLayerVersionRequest(TypedDict, closed=True):
    layer_name: "capo_lambda.types.layer_name_or_arn.LayerNameOrArn"
    """<p>The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length.</p>"""
    description: NotRequired["capo_lambda.types.description.Description"]
    """<p>The description of the version.</p>"""
    content: "capo_lambda.types.layer_version_content_input.LayerVersionContentInput"
    """<p>The function layer archive.</p>"""
    compatible_architectures: NotRequired[
        "capo_lambda.types.compatible_architectures.CompatibleArchitectures"
    ]
    """<p>A list of compatible <a href="https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html">instruction set architectures</a>.</p>"""
    compatible_runtimes: NotRequired[
        "capo_lambda.types.compatible_runtimes.CompatibleRuntimes"
    ]
    """<p>A list of compatible <a href="https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html">function runtimes</a>. Used for filtering with <a>ListLayers</a> and <a>ListLayerVersions</a>.</p> <p>The following list includes deprecated runtimes. For more information, see <a href="https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtime-support-policy">Runtime deprecation policy</a>.</p>"""
    license_info: NotRequired["capo_lambda.types.license_info.LicenseInfo"]
    """<p>The layer's software license. It can be any of the following:</p> <ul> <li> <p>An <a href="https://spdx.org/licenses/">SPDX license identifier</a>. For example, <code>MIT</code>.</p> </li> <li> <p>The URL of a license hosted on the internet. For example, <code>https://opensource.org/licenses/MIT</code>.</p> </li> <li> <p>The full text of the license.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PublishLayerVersionRequest) -> dict:
    out: dict = {}
    if "description" in value:
        out["Description"] = value["description"]
    import capo_lambda.types.layer_version_content_input

    out["Content"] = capo_lambda.types.layer_version_content_input._serialize_json(
        value["content"]
    )
    if "compatible_architectures" in value:
        import capo_lambda.types.compatible_architectures

        out["CompatibleArchitectures"] = (
            capo_lambda.types.compatible_architectures._serialize_json(
                value["compatible_architectures"]
            )
        )
    if "compatible_runtimes" in value:
        import capo_lambda.types.compatible_runtimes

        out["CompatibleRuntimes"] = (
            capo_lambda.types.compatible_runtimes._serialize_json(
                value["compatible_runtimes"]
            )
        )
    if "license_info" in value:
        out["LicenseInfo"] = value["license_info"]
    return out


def _redact_sensitive(value: PublishLayerVersionRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "content" in value:
        import capo_lambda.types.layer_version_content_input

        out["content"] = (
            capo_lambda.types.layer_version_content_input._redact_sensitive(
                value["content"]
            )
        )
    return out
