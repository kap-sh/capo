"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ContainerDistributionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_imagebuilder.errors import DeserializationError

if TYPE_CHECKING:
    import capo_imagebuilder.types.non_empty_string
    import capo_imagebuilder.types.string_list
    import capo_imagebuilder.types.target_container_repository


class ContainerDistributionConfiguration(TypedDict, closed=True):
    description: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The description of the container distribution configuration.</p>"""
    container_tags: NotRequired["capo_imagebuilder.types.string_list.StringList"]
    """<p>Tags that Image Builder applies to the distributed container image in the target repository. These are repository image tags, not resource tags.</p>"""
    target_repository: (
        "capo_imagebuilder.types.target_container_repository.TargetContainerRepository"
    )
    """<p>The destination repository for the container distribution configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ContainerDistributionConfiguration) -> dict:
    out: dict = {}
    if "description" in value:
        out["description"] = value["description"]
    if "container_tags" in value:
        import capo_imagebuilder.types.string_list

        out["containerTags"] = capo_imagebuilder.types.string_list._serialize_json(
            value["container_tags"]
        )
    import capo_imagebuilder.types.target_container_repository

    out["targetRepository"] = (
        capo_imagebuilder.types.target_container_repository._serialize_json(
            value["target_repository"]
        )
    )
    return out


def _deserialize_json(data: dict) -> ContainerDistributionConfiguration:
    out: ContainerDistributionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("containerTags") is not None:
        import capo_imagebuilder.types.string_list

        out["container_tags"] = capo_imagebuilder.types.string_list._deserialize_json(
            data["containerTags"]
        )
    if data.get("targetRepository") is not None:
        import capo_imagebuilder.types.target_container_repository

        out["target_repository"] = (
            capo_imagebuilder.types.target_container_repository._deserialize_json(
                data["targetRepository"]
            )
        )
    else:
        raise DeserializationError(
            "ContainerDistributionConfiguration.target_repository required"
        )
    return out
