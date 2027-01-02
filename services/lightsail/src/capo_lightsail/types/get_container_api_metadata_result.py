"""Generated from Smithy shape ``com.amazonaws.lightsail#GetContainerAPIMetadataResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.container_service_metadata_entry_list


class GetContainerAPIMetadataResult(TypedDict, closed=True):
    metadata: NotRequired[
        "capo_lightsail.types.container_service_metadata_entry_list.ContainerServiceMetadataEntryList"
    ]
    """<p>Metadata about Lightsail containers, such as the current version of the Lightsail Control (lightsailctl) plugin.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetContainerAPIMetadataResult:
    out: GetContainerAPIMetadataResult = {}  # type: ignore[typeddict-item]
    if data.get("metadata") is not None:
        import capo_lightsail.types.container_service_metadata_entry_list

        out["metadata"] = (
            capo_lightsail.types.container_service_metadata_entry_list._deserialize_aws_json_1_1(
                data["metadata"]
            )
        )
    return out
