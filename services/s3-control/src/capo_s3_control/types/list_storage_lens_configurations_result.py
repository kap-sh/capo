"""Generated from Smithy shape ``com.amazonaws.s3control#ListStorageLensConfigurationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.continuation_token
    import capo_s3_control.types.storage_lens_configuration_list


class ListStorageLensConfigurationsResult(TypedDict, closed=True):
    next_token: NotRequired[
        "capo_s3_control.types.continuation_token.ContinuationToken"
    ]
    """<p>If the request produced more than the maximum number of S3 Storage Lens configuration results, you can pass this value into a subsequent request to retrieve the next page of results.</p>"""
    storage_lens_configuration_list: NotRequired[
        "capo_s3_control.types.storage_lens_configuration_list.StorageLensConfigurationList"
    ]
    """<p>A list of S3 Storage Lens configurations.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ListStorageLensConfigurationsResult:
    out: ListStorageLensConfigurationsResult = {}  # type: ignore[typeddict-item]
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    if el.find("StorageLensConfiguration") is not None:
        import capo_s3_control.types.storage_lens_configuration_list

        out["storage_lens_configuration_list"] = (
            capo_s3_control.types.storage_lens_configuration_list._deserialize_xml_flat(
                el, "StorageLensConfiguration"
            )
        )
    return out
