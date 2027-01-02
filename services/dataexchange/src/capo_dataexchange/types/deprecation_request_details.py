"""Generated from Smithy shape ``com.amazonaws.dataexchange#DeprecationRequestDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.timestamp


class DeprecationRequestDetails(TypedDict, closed=True):
    deprecation_at: "capo_dataexchange.types.timestamp.Timestamp"
    """<p>A datetime in the future when the data set will be deprecated.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeprecationRequestDetails) -> dict:
    out: dict = {}
    import capo_dataexchange.types.timestamp

    out["DeprecationAt"] = capo_dataexchange.types.timestamp._serialize_json(
        value["deprecation_at"]
    )
    return out
