"""Generated from Smithy shape ``com.amazonaws.inspector2#PackageFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.number_filter
    import capo_inspector2.types.purl_qualifier_filter
    import capo_inspector2.types.runtime_reachability_filter
    import capo_inspector2.types.runtime_reachability_reason_filter
    import capo_inspector2.types.string_filter


class PackageFilter(TypedDict, closed=True):
    name: NotRequired["capo_inspector2.types.string_filter.StringFilter"]
    """<p>An object that contains details on the name of the package to filter on.</p>"""
    version: NotRequired["capo_inspector2.types.string_filter.StringFilter"]
    """<p>The package version to filter on.</p>"""
    epoch: NotRequired["capo_inspector2.types.number_filter.NumberFilter"]
    """<p>An object that contains details on the package epoch to filter on.</p>"""
    release: NotRequired["capo_inspector2.types.string_filter.StringFilter"]
    """<p>An object that contains details on the package release to filter on.</p>"""
    architecture: NotRequired["capo_inspector2.types.string_filter.StringFilter"]
    """<p>An object that contains details on the package architecture type to filter on.</p>"""
    source_layer_hash: NotRequired["capo_inspector2.types.string_filter.StringFilter"]
    """<p>An object that contains details on the source layer hash to filter on.</p>"""
    source_lambda_layer_arn: NotRequired[
        "capo_inspector2.types.string_filter.StringFilter"
    ]
    """<p>An object that describes the details of a string filter.</p>"""
    file_path: NotRequired["capo_inspector2.types.string_filter.StringFilter"]
    """<p>An object that contains details on the package file path to filter on.</p>"""
    runtime_reachability: NotRequired[
        "capo_inspector2.types.runtime_reachability_filter.RuntimeReachabilityFilter"
    ]
    """<p>An object that contains details on the runtime reachability status of the package to filter on. For more information, see <a href="https://docs.aws.amazon.com/inspector/latest/user/findings-understanding-runtime-reachability.html">Understanding runtime reachability</a> in the Amazon Inspector user guide.</p>"""
    runtime_reachability_reason: NotRequired[
        "capo_inspector2.types.runtime_reachability_reason_filter.RuntimeReachabilityReasonFilter"
    ]
    """<p>An object that contains details on the runtime reachability reason of the package to filter on. For more information, see <a href="https://docs.aws.amazon.com/inspector/latest/user/findings-understanding-runtime-reachability.html">Understanding runtime reachability</a> in the Amazon Inspector user guide.</p>"""
    purl_qualifier: NotRequired[
        "capo_inspector2.types.purl_qualifier_filter.PurlQualifierFilter"
    ]
    """<p>An object that contains details on the package URL (purl) qualifier to filter on.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PackageFilter) -> dict:
    out: dict = {}
    if "name" in value:
        import capo_inspector2.types.string_filter

        out["name"] = capo_inspector2.types.string_filter._serialize_json(value["name"])
    if "version" in value:
        import capo_inspector2.types.string_filter

        out["version"] = capo_inspector2.types.string_filter._serialize_json(
            value["version"]
        )
    if "epoch" in value:
        import capo_inspector2.types.number_filter

        out["epoch"] = capo_inspector2.types.number_filter._serialize_json(
            value["epoch"]
        )
    if "release" in value:
        import capo_inspector2.types.string_filter

        out["release"] = capo_inspector2.types.string_filter._serialize_json(
            value["release"]
        )
    if "architecture" in value:
        import capo_inspector2.types.string_filter

        out["architecture"] = capo_inspector2.types.string_filter._serialize_json(
            value["architecture"]
        )
    if "source_layer_hash" in value:
        import capo_inspector2.types.string_filter

        out["sourceLayerHash"] = capo_inspector2.types.string_filter._serialize_json(
            value["source_layer_hash"]
        )
    if "source_lambda_layer_arn" in value:
        import capo_inspector2.types.string_filter

        out["sourceLambdaLayerArn"] = (
            capo_inspector2.types.string_filter._serialize_json(
                value["source_lambda_layer_arn"]
            )
        )
    if "file_path" in value:
        import capo_inspector2.types.string_filter

        out["filePath"] = capo_inspector2.types.string_filter._serialize_json(
            value["file_path"]
        )
    if "runtime_reachability" in value:
        import capo_inspector2.types.runtime_reachability_filter

        out["runtimeReachability"] = (
            capo_inspector2.types.runtime_reachability_filter._serialize_json(
                value["runtime_reachability"]
            )
        )
    if "runtime_reachability_reason" in value:
        import capo_inspector2.types.runtime_reachability_reason_filter

        out["runtimeReachabilityReason"] = (
            capo_inspector2.types.runtime_reachability_reason_filter._serialize_json(
                value["runtime_reachability_reason"]
            )
        )
    if "purl_qualifier" in value:
        import capo_inspector2.types.purl_qualifier_filter

        out["purlQualifier"] = (
            capo_inspector2.types.purl_qualifier_filter._serialize_json(
                value["purl_qualifier"]
            )
        )
    return out


def _deserialize_json(data: dict) -> PackageFilter:
    out: PackageFilter = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_inspector2.types.string_filter

        out["name"] = capo_inspector2.types.string_filter._deserialize_json(
            data["name"]
        )
    if data.get("version") is not None:
        import capo_inspector2.types.string_filter

        out["version"] = capo_inspector2.types.string_filter._deserialize_json(
            data["version"]
        )
    if data.get("epoch") is not None:
        import capo_inspector2.types.number_filter

        out["epoch"] = capo_inspector2.types.number_filter._deserialize_json(
            data["epoch"]
        )
    if data.get("release") is not None:
        import capo_inspector2.types.string_filter

        out["release"] = capo_inspector2.types.string_filter._deserialize_json(
            data["release"]
        )
    if data.get("architecture") is not None:
        import capo_inspector2.types.string_filter

        out["architecture"] = capo_inspector2.types.string_filter._deserialize_json(
            data["architecture"]
        )
    if data.get("sourceLayerHash") is not None:
        import capo_inspector2.types.string_filter

        out["source_layer_hash"] = (
            capo_inspector2.types.string_filter._deserialize_json(
                data["sourceLayerHash"]
            )
        )
    if data.get("sourceLambdaLayerArn") is not None:
        import capo_inspector2.types.string_filter

        out["source_lambda_layer_arn"] = (
            capo_inspector2.types.string_filter._deserialize_json(
                data["sourceLambdaLayerArn"]
            )
        )
    if data.get("filePath") is not None:
        import capo_inspector2.types.string_filter

        out["file_path"] = capo_inspector2.types.string_filter._deserialize_json(
            data["filePath"]
        )
    if data.get("runtimeReachability") is not None:
        import capo_inspector2.types.runtime_reachability_filter

        out["runtime_reachability"] = (
            capo_inspector2.types.runtime_reachability_filter._deserialize_json(
                data["runtimeReachability"]
            )
        )
    if data.get("runtimeReachabilityReason") is not None:
        import capo_inspector2.types.runtime_reachability_reason_filter

        out["runtime_reachability_reason"] = (
            capo_inspector2.types.runtime_reachability_reason_filter._deserialize_json(
                data["runtimeReachabilityReason"]
            )
        )
    if data.get("purlQualifier") is not None:
        import capo_inspector2.types.purl_qualifier_filter

        out["purl_qualifier"] = (
            capo_inspector2.types.purl_qualifier_filter._deserialize_json(
                data["purlQualifier"]
            )
        )
    return out
