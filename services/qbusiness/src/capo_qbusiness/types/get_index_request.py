"""Generated from Smithy shape ``com.amazonaws.qbusiness#GetIndexRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.index_id


class GetIndexRequest(TypedDict, closed=True):
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The identifier of the Amazon Q Business application connected to the index.</p>"""
    index_id: "capo_qbusiness.types.index_id.IndexId"
    """<p>The identifier of the Amazon Q Business index you want information on.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetIndexRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetIndexRequest:
    out: GetIndexRequest = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    else:
        out["application_id"] = ""
    if data.get("indexId") is not None:
        out["index_id"] = data["indexId"]
    else:
        out["index_id"] = ""
    return out
