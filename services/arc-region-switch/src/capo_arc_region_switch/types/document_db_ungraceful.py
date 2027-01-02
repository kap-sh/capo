"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#DocumentDbUngraceful``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_arc_region_switch.types.document_db_ungraceful_behavior


class DocumentDbUngraceful(TypedDict, closed=True):
    ungraceful: NotRequired[
        "capo_arc_region_switch.types.document_db_ungraceful_behavior.DocumentDbUngracefulBehavior"
    ]
    """<p>The settings for ungraceful execution.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DocumentDbUngraceful) -> dict:
    out: dict = {}
    if "ungraceful" in value:
        import capo_arc_region_switch.types.document_db_ungraceful_behavior

        out["ungraceful"] = (
            capo_arc_region_switch.types.document_db_ungraceful_behavior._serialize_aws_json_1_0(
                value["ungraceful"]
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> DocumentDbUngraceful:
    out: DocumentDbUngraceful = {}  # type: ignore[typeddict-item]
    if data.get("ungraceful") is not None:
        import capo_arc_region_switch.types.document_db_ungraceful_behavior

        out["ungraceful"] = (
            capo_arc_region_switch.types.document_db_ungraceful_behavior._deserialize_aws_json_1_0(
                data["ungraceful"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DocumentDbUngraceful) -> dict:
    out: dict = {}
    if "ungraceful" in value:
        import capo_arc_region_switch.types.document_db_ungraceful_behavior

        out["ungraceful"] = (
            capo_arc_region_switch.types.document_db_ungraceful_behavior._serialize_cbor(
                value["ungraceful"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> DocumentDbUngraceful:
    out: DocumentDbUngraceful = {}  # type: ignore[typeddict-item]
    if data.get("ungraceful") is not None:
        import capo_arc_region_switch.types.document_db_ungraceful_behavior

        out["ungraceful"] = (
            capo_arc_region_switch.types.document_db_ungraceful_behavior._deserialize_cbor(
                data["ungraceful"]
            )
        )
    return out
