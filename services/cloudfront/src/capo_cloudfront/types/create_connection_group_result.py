"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateConnectionGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.connection_group
    import capo_cloudfront.types.string


class CreateConnectionGroupResult(TypedDict, closed=True):
    connection_group: NotRequired[
        "capo_cloudfront.types.connection_group.ConnectionGroup"
    ]
    """<p>The connection group that you created.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The current version of the connection group.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CreateConnectionGroupResult:
    out: CreateConnectionGroupResult = {}  # type: ignore[typeddict-item]
    child_connection_group = el.find("ConnectionGroup")
    if child_connection_group is not None:
        import capo_cloudfront.types.connection_group

        out["connection_group"] = (
            capo_cloudfront.types.connection_group._deserialize_xml(
                child_connection_group
            )
        )
    return out
