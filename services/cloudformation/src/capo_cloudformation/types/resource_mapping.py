"""Generated from Smithy shape ``com.amazonaws.cloudformation#ResourceMapping``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.resource_location


class ResourceMapping(TypedDict, closed=True):
    source: NotRequired["capo_cloudformation.types.resource_location.ResourceLocation"]
    """<p>The source stack <code>StackName</code> and <code>LogicalResourceId</code> for the resource being refactored.</p>"""
    destination: NotRequired[
        "capo_cloudformation.types.resource_location.ResourceLocation"
    ]
    """<p>The destination stack <code>StackName</code> and <code>LogicalResourceId</code> for the resource being refactored.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ResourceMapping, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "source" in value:
        import capo_cloudformation.types.resource_location

        capo_cloudformation.types.resource_location._serialize_query(
            value["source"], pairs, f"{key_prefix}Source"
        )
    if "destination" in value:
        import capo_cloudformation.types.resource_location

        capo_cloudformation.types.resource_location._serialize_query(
            value["destination"], pairs, f"{key_prefix}Destination"
        )


def _deserialize_query(el: Element) -> ResourceMapping:
    out: ResourceMapping = {}  # type: ignore[typeddict-item]
    child_source = el.find("Source")
    if child_source is not None:
        import capo_cloudformation.types.resource_location

        out["source"] = capo_cloudformation.types.resource_location._deserialize_query(
            child_source
        )
    child_destination = el.find("Destination")
    if child_destination is not None:
        import capo_cloudformation.types.resource_location

        out["destination"] = (
            capo_cloudformation.types.resource_location._deserialize_query(
                child_destination
            )
        )
    return out
