"""Generated from Smithy shape ``com.amazonaws.oam#ListAttachedLinksItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_oam.types.resource_types_output


class ListAttachedLinksItem(TypedDict, closed=True):
    label: NotRequired["str"]
    """<p>The label that was assigned to this link at creation, with the variables resolved to their actual values.</p>"""
    link_arn: NotRequired["str"]
    """<p>The ARN of the link.</p>"""
    resource_types: NotRequired[
        "capo_oam.types.resource_types_output.ResourceTypesOutput"
    ]
    """<p>The resource types supported by this link.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAttachedLinksItem:
    out: ListAttachedLinksItem = {}  # type: ignore[typeddict-item]
    if data.get("Label") is not None:
        out["label"] = data["Label"]
    if data.get("LinkArn") is not None:
        out["link_arn"] = data["LinkArn"]
    if data.get("ResourceTypes") is not None:
        import capo_oam.types.resource_types_output

        out["resource_types"] = capo_oam.types.resource_types_output._deserialize_json(
            data["ResourceTypes"]
        )
    return out
