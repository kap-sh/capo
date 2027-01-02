"""Generated from Smithy shape ``com.amazonaws.dataexchange#GetReceivedDataGrantRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.data_grant_arn


class GetReceivedDataGrantRequest(TypedDict, closed=True):
    data_grant_arn: "capo_dataexchange.types.data_grant_arn.DataGrantArn"
    """<p>The Amazon Resource Name (ARN) of the data grant.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetReceivedDataGrantRequest) -> dict:
    out: dict = {}
    return out
