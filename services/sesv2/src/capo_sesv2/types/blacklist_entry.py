"""Generated from Smithy shape ``com.amazonaws.sesv2#BlacklistEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.blacklisting_description
    import capo_sesv2.types.rbl_name
    import capo_sesv2.types.timestamp


class BlacklistEntry(TypedDict, closed=True):
    rbl_name: NotRequired["capo_sesv2.types.rbl_name.RblName"]
    """<p>The name of the blacklist that the IP address appears on.</p>"""
    listing_time: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The time when the blacklisting event occurred.</p>"""
    description: NotRequired[
        "capo_sesv2.types.blacklisting_description.BlacklistingDescription"
    ]
    """<p>Additional information about the blacklisting event, as provided by the blacklist maintainer.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BlacklistEntry:
    out: BlacklistEntry = {}  # type: ignore[typeddict-item]
    if data.get("RblName") is not None:
        out["rbl_name"] = data["RblName"]
    if data.get("ListingTime") is not None:
        import capo_sesv2.types.timestamp

        out["listing_time"] = capo_sesv2.types.timestamp._deserialize_json(
            data["ListingTime"]
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out
