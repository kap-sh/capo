"""Generated from Smithy shape ``com.amazonaws.rtbfabric#GetUpdateResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_rtbfabric.errors import DeserializationError

if TYPE_CHECKING:
    import capo_rtbfabric.types.update


class GetUpdateResponse(TypedDict, closed=True):
    update: "capo_rtbfabric.types.update.Update"
    """<p>The update.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetUpdateResponse) -> dict:
    out: dict = {}
    import capo_rtbfabric.types.update

    out["update"] = capo_rtbfabric.types.update.serialize_json(value["update"])
    return out


def deserialize_json(data: dict) -> GetUpdateResponse:
    out: GetUpdateResponse = {}  # type: ignore[typeddict-item]
    if data.get("update") is not None:
        import capo_rtbfabric.types.update

        out["update"] = capo_rtbfabric.types.update.deserialize_json(data["update"])
    else:
        raise DeserializationError("GetUpdateResponse.update required")
    return out


def redact_sensitive(value: GetUpdateResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "update" in value:
        import capo_rtbfabric.types.update

        out["update"] = capo_rtbfabric.types.update.redact_sensitive(value["update"])
    return out
