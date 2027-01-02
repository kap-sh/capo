"""Generated from Smithy shape ``com.amazonaws.pinpoint#CreateAppRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.create_application_request


class CreateAppRequest(TypedDict, closed=True):
    create_application_request: NotRequired[
        "capo_pinpoint.types.create_application_request.CreateApplicationRequest"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateAppRequest) -> dict:
    out: dict = {}
    if "create_application_request" in value:
        import capo_pinpoint.types.create_application_request

        out["CreateApplicationRequest"] = (
            capo_pinpoint.types.create_application_request._serialize_json(
                value["create_application_request"]
            )
        )
    return out
