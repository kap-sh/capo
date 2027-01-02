"""Generated from Smithy shape ``com.amazonaws.finspace#GetEnvironmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.environment


class GetEnvironmentResponse(TypedDict, closed=True):
    environment: NotRequired["capo_finspace.types.environment.Environment"]
    """<p>The name of the FinSpace environment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetEnvironmentResponse:
    out: GetEnvironmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("environment") is not None:
        import capo_finspace.types.environment

        out["environment"] = capo_finspace.types.environment._deserialize_json(
            data["environment"]
        )
    return out
