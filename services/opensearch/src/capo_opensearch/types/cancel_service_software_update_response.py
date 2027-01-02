"""Generated from Smithy shape ``com.amazonaws.opensearch#CancelServiceSoftwareUpdateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.service_software_options


class CancelServiceSoftwareUpdateResponse(TypedDict, closed=True):
    service_software_options: NotRequired[
        "capo_opensearch.types.service_software_options.ServiceSoftwareOptions"
    ]
    """<p>Container for the state of your domain relative to the latest service software.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CancelServiceSoftwareUpdateResponse:
    out: CancelServiceSoftwareUpdateResponse = {}  # type: ignore[typeddict-item]
    if data.get("ServiceSoftwareOptions") is not None:
        import capo_opensearch.types.service_software_options

        out["service_software_options"] = (
            capo_opensearch.types.service_software_options._deserialize_json(
                data["ServiceSoftwareOptions"]
            )
        )
    return out
