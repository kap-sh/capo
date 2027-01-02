"""Generated from Smithy shape ``com.amazonaws.auditmanager#CreateAssessmentFrameworkResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.framework


class CreateAssessmentFrameworkResponse(TypedDict, closed=True):
    framework: NotRequired["capo_auditmanager.types.framework.Framework"]
    """<p> The new framework object that the <code>CreateAssessmentFramework</code> API returned. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateAssessmentFrameworkResponse:
    out: CreateAssessmentFrameworkResponse = {}  # type: ignore[typeddict-item]
    if data.get("framework") is not None:
        import capo_auditmanager.types.framework

        out["framework"] = capo_auditmanager.types.framework._deserialize_json(
            data["framework"]
        )
    return out


def _redact_sensitive(value: CreateAssessmentFrameworkResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "framework" in value:
        import capo_auditmanager.types.framework

        out["framework"] = capo_auditmanager.types.framework._redact_sensitive(
            value["framework"]
        )
    return out
