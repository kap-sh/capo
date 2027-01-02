"""Generated from Smithy shape ``com.amazonaws.securityir#UpdateCaseStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_security_ir.types.self_managed_case_status


class UpdateCaseStatusResponse(TypedDict, closed=True):
    case_status: NotRequired[
        "capo_security_ir.types.self_managed_case_status.SelfManagedCaseStatus"
    ]
    """<p>Response element for UpdateCaseStatus showing the newly configured status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateCaseStatusResponse:
    out: UpdateCaseStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("caseStatus") is not None:
        import capo_security_ir.types.self_managed_case_status

        out["case_status"] = (
            capo_security_ir.types.self_managed_case_status._deserialize_json(
                data["caseStatus"]
            )
        )
    return out
