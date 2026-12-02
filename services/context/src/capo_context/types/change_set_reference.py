"""Generated from Smithy shape ``com.amazonaws.context#ChangeSetReference``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.change_set_id


class ChangeSetReference(TypedDict, closed=True):
    change_set_id: "capo_context.types.change_set_id.ChangeSetId"
    """<p>The ID of a change set that the task created. Pass it to GetChangeSet to read the change set.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ChangeSetReference) -> dict:
    out: dict = {}
    out["changeSetId"] = value["change_set_id"]
    return out


def deserialize_cbor(data: dict) -> ChangeSetReference:
    out: ChangeSetReference = {}  # type: ignore[typeddict-item]
    if data.get("changeSetId") is not None:
        out["change_set_id"] = data["changeSetId"]
    else:
        out["change_set_id"] = ""
    return out
