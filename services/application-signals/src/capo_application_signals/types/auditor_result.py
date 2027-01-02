"""Generated from Smithy shape ``com.amazonaws.applicationsignals#AuditorResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_signals.types.data_map
    import capo_application_signals.types.severity


class AuditorResult(TypedDict, closed=True):
    auditor: NotRequired["str"]
    """<p>The name of the auditor algorithm that generated this result.</p>"""
    description: NotRequired["str"]
    """<p>A detailed description of the audit finding, explaining what was observed and potential implications.</p>"""
    data: NotRequired["capo_application_signals.types.data_map.DataMap"]
    """<p>This is a string-to-string map. It contains additional data about the result of an automated audit analysis.</p>"""
    severity: NotRequired["capo_application_signals.types.severity.Severity"]
    """<p>The severity level of this audit finding, indicating the importance and potential impact of the issue.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AuditorResult:
    out: AuditorResult = {}  # type: ignore[typeddict-item]
    if data.get("Auditor") is not None:
        out["auditor"] = data["Auditor"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Data") is not None:
        import capo_application_signals.types.data_map

        out["data"] = capo_application_signals.types.data_map._deserialize_json(
            data["Data"]
        )
    if data.get("Severity") is not None:
        import capo_application_signals.types.severity

        out["severity"] = capo_application_signals.types.severity._deserialize_json(
            data["Severity"]
        )
    return out
