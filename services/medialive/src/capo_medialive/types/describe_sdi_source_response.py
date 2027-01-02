"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeSdiSourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.sdi_source


class DescribeSdiSourceResponse(TypedDict, closed=True):
    sdi_source: NotRequired["capo_medialive.types.sdi_source.SdiSource"]
    """Settings for the SDI source."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeSdiSourceResponse:
    out: DescribeSdiSourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("sdiSource") is not None:
        import capo_medialive.types.sdi_source

        out["sdi_source"] = capo_medialive.types.sdi_source._deserialize_json(
            data["sdiSource"]
        )
    return out
