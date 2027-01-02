"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#Record``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.record_format


class Record(TypedDict, closed=True):
    data: NotRequired["str"]
    """<p>The data content of the test record used for pipeline validation.</p>"""
    type: NotRequired["capo_observabilityadmin.types.record_format.RecordFormat"]
    """<p>The type of the test record, indicating the format or category of the data.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Record) -> dict:
    out: dict = {}
    if "data" in value:
        out["Data"] = value["data"]
    if "type" in value:
        import capo_observabilityadmin.types.record_format

        out["Type"] = capo_observabilityadmin.types.record_format._serialize_json(
            value["type"]
        )
    return out


def _deserialize_json(data: dict) -> Record:
    out: Record = {}  # type: ignore[typeddict-item]
    if data.get("Data") is not None:
        out["data"] = data["Data"]
    if data.get("Type") is not None:
        import capo_observabilityadmin.types.record_format

        out["type"] = capo_observabilityadmin.types.record_format._deserialize_json(
            data["Type"]
        )
    return out
