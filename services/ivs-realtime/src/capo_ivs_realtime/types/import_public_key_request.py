"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#ImportPublicKeyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs_realtime.types.public_key_material
    import capo_ivs_realtime.types.public_key_name
    import capo_ivs_realtime.types.tags


class ImportPublicKeyRequest(TypedDict, closed=True):
    public_key_material: "capo_ivs_realtime.types.public_key_material.PublicKeyMaterial"
    """<p>The content of the public key to be imported.</p>"""
    name: NotRequired["capo_ivs_realtime.types.public_key_name.PublicKeyName"]
    """<p>Name of the public key to be imported.</p>"""
    tags: NotRequired["capo_ivs_realtime.types.tags.Tags"]
    """<p>Tags attached to the resource. Array of maps, each of the form <code>string:string (key:value)</code>. See <a href="https://docs.aws.amazon.com/tag-editor/latest/userguide/best-practices-and-strats.html">Best practices and strategies</a> in <i>Tagging AWS Resources and Tag Editor</i> for details, including restrictions that apply to tags and "Tag naming limits and requirements"; Amazon IVS has no constraints on tags beyond what is documented there.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ImportPublicKeyRequest) -> dict:
    out: dict = {}
    out["publicKeyMaterial"] = value["public_key_material"]
    if "name" in value:
        out["name"] = value["name"]
    if "tags" in value:
        import capo_ivs_realtime.types.tags

        out["tags"] = capo_ivs_realtime.types.tags._serialize_json(value["tags"])
    return out
