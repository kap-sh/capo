"""Generated from Smithy shape ``com.amazonaws.opensearch#SoftwareUpdateOptionsStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.option_status
    import capo_opensearch.types.software_update_options


class SoftwareUpdateOptionsStatus(TypedDict, closed=True):
    options: NotRequired[
        "capo_opensearch.types.software_update_options.SoftwareUpdateOptions"
    ]
    """<p>The service software update options for a domain.</p>"""
    status: NotRequired["capo_opensearch.types.option_status.OptionStatus"]
    """<p>The status of service software update options, including creation date and last updated date.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SoftwareUpdateOptionsStatus:
    out: SoftwareUpdateOptionsStatus = {}  # type: ignore[typeddict-item]
    if data.get("Options") is not None:
        import capo_opensearch.types.software_update_options

        out["options"] = (
            capo_opensearch.types.software_update_options._deserialize_json(
                data["Options"]
            )
        )
    if data.get("Status") is not None:
        import capo_opensearch.types.option_status

        out["status"] = capo_opensearch.types.option_status._deserialize_json(
            data["Status"]
        )
    return out
