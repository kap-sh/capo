"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetAppsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.applications_response


class GetAppsResponse(TypedDict, closed=True):
    applications_response: NotRequired[
        "capo_pinpoint.types.applications_response.ApplicationsResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAppsResponse:
    out: GetAppsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationsResponse") is not None:
        import capo_pinpoint.types.applications_response

        out["applications_response"] = (
            capo_pinpoint.types.applications_response._deserialize_json(
                data["ApplicationsResponse"]
            )
        )
    return out
