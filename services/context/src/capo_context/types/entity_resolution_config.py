"""Generated from Smithy shape ``com.amazonaws.context#EntityResolutionConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.entity_resolution_status


class EntityResolutionConfig(TypedDict, closed=True):
    status: NotRequired[
        "capo_context.types.entity_resolution_status.EntityResolutionStatus"
    ]
    """<p>Specifies whether entity resolution and AWS Glue Data Catalog grounding run. A resource that has never set it reads ENABLED. DISABLED stops new runs. A run already started finishes its current step, and a grounding pass that spans several steps stops at the next one.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EntityResolutionConfig) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_context.types.entity_resolution_status

        out["status"] = capo_context.types.entity_resolution_status._serialize_cbor(
            value["status"]
        )
    return out


def _deserialize_cbor(data: dict) -> EntityResolutionConfig:
    out: EntityResolutionConfig = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_context.types.entity_resolution_status

        out["status"] = capo_context.types.entity_resolution_status._deserialize_cbor(
            data["status"]
        )
    return out
