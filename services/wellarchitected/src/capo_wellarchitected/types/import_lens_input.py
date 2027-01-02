"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ImportLensInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.client_request_token
    import capo_wellarchitected.types.lens_alias
    import capo_wellarchitected.types.lens_json
    import capo_wellarchitected.types.tag_map


class ImportLensInput(TypedDict, closed=True):
    lens_alias: NotRequired["capo_wellarchitected.types.lens_alias.LensAlias"]
    json_string: NotRequired["capo_wellarchitected.types.lens_json.LensJSON"]
    """<p>The JSON representation of a lens.</p>"""
    client_request_token: NotRequired[
        "capo_wellarchitected.types.client_request_token.ClientRequestToken"
    ]
    tags: NotRequired["capo_wellarchitected.types.tag_map.TagMap"]
    """<p>Tags to associate to a lens.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ImportLensInput) -> dict:
    out: dict = {}
    if "lens_alias" in value:
        out["LensAlias"] = value["lens_alias"]
    if "json_string" in value:
        out["JSONString"] = value["json_string"]
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "tags" in value:
        import capo_wellarchitected.types.tag_map

        out["Tags"] = capo_wellarchitected.types.tag_map._serialize_json(value["tags"])
    return out
