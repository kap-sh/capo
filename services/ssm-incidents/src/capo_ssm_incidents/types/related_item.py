"""Generated from Smithy shape ``com.amazonaws.ssmincidents#RelatedItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ssm_incidents.errors import DeserializationError

if TYPE_CHECKING:
    import capo_ssm_incidents.types.generated_id
    import capo_ssm_incidents.types.item_identifier


class RelatedItem(TypedDict, closed=True):
    identifier: "capo_ssm_incidents.types.item_identifier.ItemIdentifier"
    """<p>Details about the related item.</p>"""
    title: NotRequired["str"]
    """<p>The title of the related item.</p>"""
    generated_id: NotRequired["capo_ssm_incidents.types.generated_id.GeneratedId"]
    """<p>A unique ID for a <code>RelatedItem</code>.</p> <important> <p>Don't specify this parameter when you add a <code>RelatedItem</code> by using the <a>UpdateRelatedItems</a> API action.</p> </important>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RelatedItem) -> dict:
    out: dict = {}
    import capo_ssm_incidents.types.item_identifier

    out["identifier"] = capo_ssm_incidents.types.item_identifier._serialize_json(
        value["identifier"]
    )
    if "title" in value:
        out["title"] = value["title"]
    if "generated_id" in value:
        out["generatedId"] = value["generated_id"]
    return out


def _deserialize_json(data: dict) -> RelatedItem:
    out: RelatedItem = {}  # type: ignore[typeddict-item]
    if data.get("identifier") is not None:
        import capo_ssm_incidents.types.item_identifier

        out["identifier"] = capo_ssm_incidents.types.item_identifier._deserialize_json(
            data["identifier"]
        )
    else:
        raise DeserializationError("RelatedItem.identifier required")
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("generatedId") is not None:
        out["generated_id"] = data["generatedId"]
    return out
