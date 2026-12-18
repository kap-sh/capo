"""Generated from Smithy shape ``com.amazonaws.finspace#GetKxDataviewRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.database_name
    import capo_finspace.types.environment_id
    import capo_finspace.types.kx_dataview_name


class GetKxDataviewRequest(TypedDict, closed=True):
    environment_id: "capo_finspace.types.environment_id.EnvironmentId"
    """<p>A unique identifier for the kdb environment, from where you want to retrieve the dataview details.</p>"""
    database_name: "capo_finspace.types.database_name.DatabaseName"
    """<p> The name of the database where you created the dataview.</p>"""
    dataview_name: "capo_finspace.types.kx_dataview_name.KxDataviewName"
    """<p>A unique identifier for the dataview.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetKxDataviewRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetKxDataviewRequest:
    out: GetKxDataviewRequest = {}  # type: ignore[typeddict-item]
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    else:
        out["environment_id"] = ""
    if data.get("databaseName") is not None:
        out["database_name"] = data["databaseName"]
    else:
        out["database_name"] = ""
    if data.get("dataviewName") is not None:
        out["dataview_name"] = data["dataviewName"]
    else:
        out["dataview_name"] = ""
    return out
