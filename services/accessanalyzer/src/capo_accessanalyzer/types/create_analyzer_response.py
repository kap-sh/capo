"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#CreateAnalyzerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_accessanalyzer.types.analyzer_arn


class CreateAnalyzerResponse(TypedDict, closed=True):
    arn: NotRequired["capo_accessanalyzer.types.analyzer_arn.AnalyzerArn"]
    """<p>The ARN of the analyzer that was created by the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateAnalyzerResponse:
    out: CreateAnalyzerResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    return out
