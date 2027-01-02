"""Generated from Smithy shape ``com.amazonaws.connectcases#UpdateLayoutRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.domain_id
    import capo_connectcases.types.identifier_type
    import capo_connectcases.types.layout_content
    import capo_connectcases.types.layout_id
    import capo_connectcases.types.layout_name


class UpdateLayoutRequest(TypedDict, closed=True):
    domain_id: "capo_connectcases.types.domain_id.DomainId"
    """<p>The unique identifier of the Cases domain. </p>"""
    layout_id: "capo_connectcases.types.layout_id.LayoutId"
    """<p>The unique identifier of the layout.</p>"""
    name: NotRequired["capo_connectcases.types.layout_name.LayoutName"]
    """<p>The name of the layout. It must be unique per domain.</p>"""
    content: NotRequired["capo_connectcases.types.layout_content.LayoutContent"]
    """<p>Information about which fields will be present in the layout, the order of the fields.</p>"""
    identifier_type: NotRequired[
        "capo_connectcases.types.identifier_type.IdentifierType"
    ]
    """<p>Specifies how to read <code>layoutId</code>. To identify the layout by its name, set this to <code>NAME</code>. The default is <code>ID</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateLayoutRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "content" in value:
        import capo_connectcases.types.layout_content

        out["content"] = capo_connectcases.types.layout_content._serialize_json(
            value["content"]
        )
    return out
