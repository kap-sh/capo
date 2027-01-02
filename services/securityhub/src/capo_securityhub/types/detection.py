"""Generated from Smithy shape ``com.amazonaws.securityhub#Detection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.sequence


class Detection(TypedDict, closed=True):
    sequence: NotRequired["capo_securityhub.types.sequence.Sequence"]
    """<p> Provides details about an attack sequence. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Detection) -> dict:
    out: dict = {}
    if "sequence" in value:
        import capo_securityhub.types.sequence

        out["Sequence"] = capo_securityhub.types.sequence._serialize_json(
            value["sequence"]
        )
    return out


def _deserialize_json(data: dict) -> Detection:
    out: Detection = {}  # type: ignore[typeddict-item]
    if data.get("Sequence") is not None:
        import capo_securityhub.types.sequence

        out["sequence"] = capo_securityhub.types.sequence._deserialize_json(
            data["Sequence"]
        )
    return out
