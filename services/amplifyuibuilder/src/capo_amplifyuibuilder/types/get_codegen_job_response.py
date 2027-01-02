"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#GetCodegenJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.codegen_job


class GetCodegenJobResponse(TypedDict, closed=True):
    job: NotRequired["capo_amplifyuibuilder.types.codegen_job.CodegenJob"]
    """<p>The configuration settings for the code generation job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCodegenJobResponse:
    out: GetCodegenJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("job") is not None:
        import capo_amplifyuibuilder.types.codegen_job

        out["job"] = capo_amplifyuibuilder.types.codegen_job._deserialize_json(
            data["job"]
        )
    return out
