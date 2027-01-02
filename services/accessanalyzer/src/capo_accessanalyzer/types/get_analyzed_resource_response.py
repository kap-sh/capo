"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#GetAnalyzedResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_accessanalyzer.types.analyzed_resource


class GetAnalyzedResourceResponse(TypedDict, closed=True):
    resource: NotRequired[
        "capo_accessanalyzer.types.analyzed_resource.AnalyzedResource"
    ]
    """<p>An <code>AnalyzedResource</code> object that contains information that IAM Access Analyzer found when it analyzed the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAnalyzedResourceResponse:
    out: GetAnalyzedResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("resource") is not None:
        import capo_accessanalyzer.types.analyzed_resource

        out["resource"] = capo_accessanalyzer.types.analyzed_resource._deserialize_json(
            data["resource"]
        )
    return out
