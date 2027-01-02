"""Generated from Smithy shape ``com.amazonaws.dataexchange#AssetConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.list_of_tag


class AssetConfiguration(TypedDict, closed=True):
    tags: NotRequired["capo_dataexchange.types.list_of_tag.ListOfTag"]
    """<p>The tags to be applied to assets created by the job.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssetConfiguration) -> dict:
    out: dict = {}
    if "tags" in value:
        import capo_dataexchange.types.list_of_tag

        out["Tags"] = capo_dataexchange.types.list_of_tag._serialize_json(value["tags"])
    return out


def _deserialize_json(data: dict) -> AssetConfiguration:
    out: AssetConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_dataexchange.types.list_of_tag

        out["tags"] = capo_dataexchange.types.list_of_tag._deserialize_json(
            data["Tags"]
        )
    return out
