"""Generated from Smithy shape ``com.amazonaws.securityhub#ExportOutputSummary``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_securityhub.errors import DeserializationError
from capo_securityhub.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_securityhub.types.findings_output_summary


class ExportOutputSummaryFindingsMember(TypedDict, closed=True):
    Findings: "capo_securityhub.types.findings_output_summary.FindingsOutputSummary"


ExportOutputSummary: TypeAlias = ExportOutputSummaryFindingsMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExportOutputSummary:
    if data.get("Findings") is not None:
        import capo_securityhub.types.findings_output_summary

        return {
            "Findings": capo_securityhub.types.findings_output_summary._deserialize_json(
                data["Findings"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ExportOutputSummary: no recognized variant key")
