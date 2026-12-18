"""Generated from Smithy shape ``com.amazonaws.dataexchange#UpdateRevisionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.__boolean
    import capo_dataexchange.types.__string_min0_max16384
    import capo_dataexchange.types.id


class UpdateRevisionRequest(TypedDict, closed=True):
    comment: NotRequired[
        "capo_dataexchange.types.__string_min0_max16384.__stringMin0Max16384"
    ]
    """<p>An optional comment about the revision.</p>"""
    data_set_id: "capo_dataexchange.types.id.Id"
    """<p>The unique identifier for a data set.</p>"""
    finalized: "capo_dataexchange.types.__boolean.__boolean"
    """<p>Finalizing a revision tells AWS Data Exchange that your changes to the assets in the revision are complete. After it's in this read-only state, you can publish the revision to your products.</p>"""
    revision_id: "capo_dataexchange.types.id.Id"
    """<p>The unique identifier for a revision.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateRevisionRequest) -> dict:
    out: dict = {}
    if "comment" in value:
        out["Comment"] = value["comment"]
    out["Finalized"] = value.get("finalized", False)
    return out


def deserialize_json(data: dict) -> UpdateRevisionRequest:
    out: UpdateRevisionRequest = {}  # type: ignore[typeddict-item]
    if data.get("Comment") is not None:
        out["comment"] = data["Comment"]
    if data.get("DataSetId") is not None:
        out["data_set_id"] = data["DataSetId"]
    else:
        out["data_set_id"] = ""
    if data.get("Finalized") is not None:
        out["finalized"] = data["Finalized"]
    else:
        out["finalized"] = False
    if data.get("RevisionId") is not None:
        out["revision_id"] = data["RevisionId"]
    else:
        out["revision_id"] = ""
    return out
