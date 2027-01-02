"""Generated from Smithy shape ``com.amazonaws.opensearch#GetCompatibleVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.compatible_versions_list


class GetCompatibleVersionsResponse(TypedDict, closed=True):
    compatible_versions: NotRequired[
        "capo_opensearch.types.compatible_versions_list.CompatibleVersionsList"
    ]
    """<p>A map of OpenSearch or Elasticsearch versions and the versions you can upgrade them to.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCompatibleVersionsResponse:
    out: GetCompatibleVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("CompatibleVersions") is not None:
        import capo_opensearch.types.compatible_versions_list

        out["compatible_versions"] = (
            capo_opensearch.types.compatible_versions_list._deserialize_json(
                data["CompatibleVersions"]
            )
        )
    return out
