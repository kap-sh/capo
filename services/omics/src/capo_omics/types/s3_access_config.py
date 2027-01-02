"""Generated from Smithy shape ``com.amazonaws.omics#S3AccessConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.access_log_location


class S3AccessConfig(TypedDict, closed=True):
    access_log_location: NotRequired[
        "capo_omics.types.access_log_location.AccessLogLocation"
    ]
    """<p>Location of the access logs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: S3AccessConfig) -> dict:
    out: dict = {}
    if "access_log_location" in value:
        out["accessLogLocation"] = value["access_log_location"]
    return out
