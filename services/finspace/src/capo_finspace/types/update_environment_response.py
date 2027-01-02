"""Generated from Smithy shape ``com.amazonaws.finspace#UpdateEnvironmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.environment


class UpdateEnvironmentResponse(TypedDict, closed=True):
    environment: NotRequired["capo_finspace.types.environment.Environment"]
    """<p>Returns the FinSpace environment object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateEnvironmentResponse:
    out: UpdateEnvironmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("environment") is not None:
        import capo_finspace.types.environment

        out["environment"] = capo_finspace.types.environment._deserialize_json(
            data["environment"]
        )
    return out
