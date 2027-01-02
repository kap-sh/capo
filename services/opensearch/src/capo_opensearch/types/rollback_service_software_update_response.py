"""Generated from Smithy shape ``com.amazonaws.opensearch#RollbackServiceSoftwareUpdateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.rollback_service_software_options


class RollbackServiceSoftwareUpdateResponse(TypedDict, closed=True):
    rollback_service_software_options: NotRequired[
        "capo_opensearch.types.rollback_service_software_options.RollbackServiceSoftwareOptions"
    ]
    """<p>The rollback options for the service software update.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RollbackServiceSoftwareUpdateResponse:
    out: RollbackServiceSoftwareUpdateResponse = {}  # type: ignore[typeddict-item]
    if data.get("RollbackServiceSoftwareOptions") is not None:
        import capo_opensearch.types.rollback_service_software_options

        out["rollback_service_software_options"] = (
            capo_opensearch.types.rollback_service_software_options._deserialize_json(
                data["RollbackServiceSoftwareOptions"]
            )
        )
    return out
