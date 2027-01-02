"""Generated from Smithy shape ``com.amazonaws.connect#UserSearchFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.control_plane_tag_filter
    import capo_connect.types.control_plane_user_attribute_filter


class UserSearchFilter(TypedDict, closed=True):
    tag_filter: NotRequired[
        "capo_connect.types.control_plane_tag_filter.ControlPlaneTagFilter"
    ]
    user_attribute_filter: NotRequired[
        "capo_connect.types.control_plane_user_attribute_filter.ControlPlaneUserAttributeFilter"
    ]
    """<p>An object that can be used to specify Tag conditions or Hierarchy Group conditions inside the SearchFilter.</p> <p>This accepts an <code>OR</code> of <code>AND</code> (List of List) input where:</p> <ul> <li> <p>The top level list specifies conditions that need to be applied with <code>OR</code> operator.</p> </li> <li> <p>The inner list specifies conditions that need to be applied with <code>AND</code> operator.</p> </li> </ul> <note> <p>Only one field can be populated. This object can’t be used along with TagFilter. Request can either contain TagFilter or UserAttributeFilter if SearchFilter is specified, combination of both is not supported and such request will throw AccessDeniedException.</p> </note>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UserSearchFilter) -> dict:
    out: dict = {}
    if "tag_filter" in value:
        import capo_connect.types.control_plane_tag_filter

        out["TagFilter"] = capo_connect.types.control_plane_tag_filter._serialize_json(
            value["tag_filter"]
        )
    if "user_attribute_filter" in value:
        import capo_connect.types.control_plane_user_attribute_filter

        out["UserAttributeFilter"] = (
            capo_connect.types.control_plane_user_attribute_filter._serialize_json(
                value["user_attribute_filter"]
            )
        )
    return out
