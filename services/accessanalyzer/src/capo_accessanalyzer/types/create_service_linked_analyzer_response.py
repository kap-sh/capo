"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#CreateServiceLinkedAnalyzerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_accessanalyzer.types.analyzer_arn


class CreateServiceLinkedAnalyzerResponse(TypedDict, closed=True):
    arn: NotRequired["capo_accessanalyzer.types.analyzer_arn.AnalyzerArn"]
    """<p>The ARN of the service-linked analyzer that was created by the request. The analyzer name follows the format <code>_AccessAnalyzerFor{ServiceName}-{Id}</code> where <code>Id</code> is a randomly generated identifier.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateServiceLinkedAnalyzerResponse:
    out: CreateServiceLinkedAnalyzerResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    return out
