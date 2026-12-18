"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#DeleteServiceLinkedAnalyzerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_accessanalyzer.types.analyzer_name


class DeleteServiceLinkedAnalyzerRequest(TypedDict, closed=True):
    analyzer_name: "capo_accessanalyzer.types.analyzer_name.AnalyzerName"
    """<p>The name of the service-linked analyzer to delete. Service-linked analyzer names follow the format <code>_AccessAnalyzerFor{ServiceName}-{Id}</code>.</p>"""
    client_token: NotRequired["str"]
    """<p>A client token.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteServiceLinkedAnalyzerRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteServiceLinkedAnalyzerRequest:
    out: DeleteServiceLinkedAnalyzerRequest = {}  # type: ignore[typeddict-item]
    if data.get("analyzerName") is not None:
        out["analyzer_name"] = data["analyzerName"]
    else:
        out["analyzer_name"] = ""
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
