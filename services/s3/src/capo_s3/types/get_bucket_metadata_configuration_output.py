"""Generated from Smithy shape ``com.amazonaws.s3#GetBucketMetadataConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.get_bucket_metadata_configuration_result


class GetBucketMetadataConfigurationOutput(TypedDict, closed=True):
    get_bucket_metadata_configuration_result: NotRequired[
        "capo_s3.types.get_bucket_metadata_configuration_result.GetBucketMetadataConfigurationResult"
    ]
    """<p> The metadata configuration for the general purpose bucket. </p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetBucketMetadataConfigurationOutput:
    out: GetBucketMetadataConfigurationOutput = {}  # type: ignore[typeddict-item]
    child_get_bucket_metadata_configuration_result = el.find(
        "GetBucketMetadataConfigurationResult"
    )
    if child_get_bucket_metadata_configuration_result is not None:
        import capo_s3.types.get_bucket_metadata_configuration_result

        out["get_bucket_metadata_configuration_result"] = (
            capo_s3.types.get_bucket_metadata_configuration_result._deserialize_xml(
                child_get_bucket_metadata_configuration_result
            )
        )
    return out
