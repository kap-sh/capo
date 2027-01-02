"""Generated from Smithy shape ``com.amazonaws.customerprofiles#StartUploadJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name


class StartUploadJobRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain containing the upload job to start. </p>"""
    job_id: "capo_customer_profiles.types.name.name"
    """<p>The unique identifier of the upload job to start. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartUploadJobRequest) -> dict:
    out: dict = {}
    return out
