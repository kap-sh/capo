"""Generated from Smithy shape ``com.amazonaws.iot#TestAuthorizationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.auth_results


class TestAuthorizationResponse(TypedDict, closed=True):
    auth_results: NotRequired["capo_iot.types.auth_results.AuthResults"]
    """<p>The authentication results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TestAuthorizationResponse:
    out: TestAuthorizationResponse = {}  # type: ignore[typeddict-item]
    if data.get("authResults") is not None:
        import capo_iot.types.auth_results

        out["auth_results"] = capo_iot.types.auth_results._deserialize_json(
            data["authResults"]
        )
    return out
