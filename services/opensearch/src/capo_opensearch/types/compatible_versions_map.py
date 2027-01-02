"""Generated from Smithy shape ``com.amazonaws.opensearch#CompatibleVersionsMap``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.version_list
    import capo_opensearch.types.version_string


class CompatibleVersionsMap(TypedDict, closed=True):
    source_version: NotRequired["capo_opensearch.types.version_string.VersionString"]
    """<p>The current version that the OpenSearch Service domain is running.</p>"""
    target_versions: NotRequired["capo_opensearch.types.version_list.VersionList"]
    """<p>The possible versions that you can upgrade the domain to.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CompatibleVersionsMap:
    out: CompatibleVersionsMap = {}  # type: ignore[typeddict-item]
    if data.get("SourceVersion") is not None:
        out["source_version"] = data["SourceVersion"]
    if data.get("TargetVersions") is not None:
        import capo_opensearch.types.version_list

        out["target_versions"] = capo_opensearch.types.version_list._deserialize_json(
            data["TargetVersions"]
        )
    return out
