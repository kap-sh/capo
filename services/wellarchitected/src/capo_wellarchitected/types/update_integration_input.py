"""Generated from Smithy shape ``com.amazonaws.wellarchitected#UpdateIntegrationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.client_request_token
    import capo_wellarchitected.types.integrating_service
    import capo_wellarchitected.types.workload_id


class UpdateIntegrationInput(TypedDict, closed=True):
    workload_id: "capo_wellarchitected.types.workload_id.WorkloadId"
    client_request_token: NotRequired[
        "capo_wellarchitected.types.client_request_token.ClientRequestToken"
    ]
    integrating_service: NotRequired[
        "capo_wellarchitected.types.integrating_service.IntegratingService"
    ]
    """<p>Which integrated service to update.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateIntegrationInput) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "integrating_service" in value:
        import capo_wellarchitected.types.integrating_service

        out["IntegratingService"] = (
            capo_wellarchitected.types.integrating_service._serialize_json(
                value["integrating_service"]
            )
        )
    return out
