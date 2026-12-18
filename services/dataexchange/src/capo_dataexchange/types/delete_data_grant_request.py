"""Generated from Smithy shape ``com.amazonaws.dataexchange#DeleteDataGrantRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.data_grant_id


class DeleteDataGrantRequest(TypedDict, closed=True):
    data_grant_id: "capo_dataexchange.types.data_grant_id.DataGrantId"
    """<p>The ID of the data grant to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteDataGrantRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteDataGrantRequest:
    out: DeleteDataGrantRequest = {}  # type: ignore[typeddict-item]
    if data.get("DataGrantId") is not None:
        out["data_grant_id"] = data["DataGrantId"]
    else:
        out["data_grant_id"] = ""
    return out
