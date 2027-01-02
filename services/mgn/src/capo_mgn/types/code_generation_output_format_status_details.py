"""Generated from Smithy shape ``com.amazonaws.mgn#CodeGenerationOutputFormatStatusDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.code_generation_output_format_status
    import capo_mgn.types.large_bounded_string


class CodeGenerationOutputFormatStatusDetails(TypedDict, closed=True):
    status: NotRequired[
        "capo_mgn.types.code_generation_output_format_status.CodeGenerationOutputFormatStatus"
    ]
    """<p>The status of the code generation for this output format.</p>"""
    status_detail_list: NotRequired[
        "capo_mgn.types.large_bounded_string.LargeBoundedString"
    ]
    """<p>A list of detailed status information for the code generation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CodeGenerationOutputFormatStatusDetails:
    out: CodeGenerationOutputFormatStatusDetails = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("statusDetailList") is not None:
        out["status_detail_list"] = data["statusDetailList"]
    return out
