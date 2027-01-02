"""Generated from Smithy shape ``com.amazonaws.iotsitewise#SourceDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.kendra_source_detail


class SourceDetail(TypedDict, closed=True):
    kendra: NotRequired[
        "capo_iotsitewise.types.kendra_source_detail.KendraSourceDetail"
    ]
    """<p>Contains details about the Kendra dataset source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SourceDetail) -> dict:
    out: dict = {}
    if "kendra" in value:
        import capo_iotsitewise.types.kendra_source_detail

        out["kendra"] = capo_iotsitewise.types.kendra_source_detail._serialize_json(
            value["kendra"]
        )
    return out


def _deserialize_json(data: dict) -> SourceDetail:
    out: SourceDetail = {}  # type: ignore[typeddict-item]
    if data.get("kendra") is not None:
        import capo_iotsitewise.types.kendra_source_detail

        out["kendra"] = capo_iotsitewise.types.kendra_source_detail._deserialize_json(
            data["kendra"]
        )
    return out
