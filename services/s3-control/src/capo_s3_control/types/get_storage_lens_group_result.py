"""Generated from Smithy shape ``com.amazonaws.s3control#GetStorageLensGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.storage_lens_group


class GetStorageLensGroupResult(TypedDict, closed=True):
    storage_lens_group: NotRequired[
        "capo_s3_control.types.storage_lens_group.StorageLensGroup"
    ]
    """<p> The name of the Storage Lens group that you're trying to retrieve the configuration details for. </p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetStorageLensGroupResult:
    out: GetStorageLensGroupResult = {}  # type: ignore[typeddict-item]
    child_storage_lens_group = el.find("StorageLensGroup")
    if child_storage_lens_group is not None:
        import capo_s3_control.types.storage_lens_group

        out["storage_lens_group"] = (
            capo_s3_control.types.storage_lens_group._deserialize_xml(
                child_storage_lens_group
            )
        )
    return out
