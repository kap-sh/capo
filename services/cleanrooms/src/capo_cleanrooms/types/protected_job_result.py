"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ProtectedJobResult``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.protected_job_output


class ProtectedJobResult(TypedDict, closed=True):
    output: "capo_cleanrooms.types.protected_job_output.ProtectedJobOutput"
    """<p> The output of the protected job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProtectedJobResult:
    out: ProtectedJobResult = {}  # type: ignore[typeddict-item]
    if data.get("output") is not None:
        import capo_cleanrooms.types.protected_job_output

        out["output"] = capo_cleanrooms.types.protected_job_output._deserialize_json(
            data["output"]
        )
    else:
        out["output"] = {"$unknown": {"name": ""}}
    return out
