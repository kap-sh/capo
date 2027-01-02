"""Generated from Smithy shape ``com.amazonaws.medicalimaging#Overrides``."""

from typing_extensions import NotRequired, TypedDict


class Overrides(TypedDict, closed=True):
    forced: NotRequired["bool"]
    """<p>Providing this parameter will force completion of the <code>CopyImageSet</code> and <code>UpdateImageSetMetadata</code> actions, even if metadata is inconsistent at the Patient, Study, and/or Series levels.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Overrides:
    out: Overrides = {}  # type: ignore[typeddict-item]
    if data.get("forced") is not None:
        out["forced"] = data["forced"]
    return out
