"""Generated from Smithy shape ``com.amazonaws.qbusiness#DeleteDataAccessorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.data_accessor_id


class DeleteDataAccessorRequest(TypedDict, closed=True):
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The unique identifier of the Amazon Q Business application.</p>"""
    data_accessor_id: "capo_qbusiness.types.data_accessor_id.DataAccessorId"
    """<p>The unique identifier of the data accessor to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteDataAccessorRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteDataAccessorRequest:
    out: DeleteDataAccessorRequest = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    else:
        out["application_id"] = ""
    if data.get("dataAccessorId") is not None:
        out["data_accessor_id"] = data["dataAccessorId"]
    else:
        out["data_accessor_id"] = ""
    return out
