"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#TagKeyOnly``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.tag_key


class TagKeyOnly(TypedDict, closed=True):
    key: NotRequired["capo_elastic_load_balancing.types.tag_key.TagKey"]
    """<p>The name of the key.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: TagKeyOnly, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "key" in value:
        pairs.append((f"{key_prefix}Key", str(value["key"])))
