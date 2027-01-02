"""Generated from Smithy shape ``com.amazonaws.cloudsearch#UpdateAvailabilityOptionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudsearch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudsearch.types.availability_options_status


class UpdateAvailabilityOptionsResponse(TypedDict, closed=True):
    availability_options: NotRequired[
        "capo_cloudsearch.types.availability_options_status.AvailabilityOptionsStatus"
    ]
    """<p>The newly-configured availability options. Indicates whether Multi-AZ is enabled for the domain. </p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> UpdateAvailabilityOptionsResponse:
    out: UpdateAvailabilityOptionsResponse = {}  # type: ignore[typeddict-item]
    child_availability_options = el.find("AvailabilityOptions")
    if child_availability_options is not None:
        import capo_cloudsearch.types.availability_options_status

        out["availability_options"] = (
            capo_cloudsearch.types.availability_options_status._deserialize_query(
                child_availability_options
            )
        )
    return out
