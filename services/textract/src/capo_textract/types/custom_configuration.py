"""Generated from Smithy shape ``com.amazonaws.textract#CustomConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.blueprint_items
    import capo_textract.types.fallback_blueprint_items


class CustomConfiguration(TypedDict, closed=True):
    blueprints: "capo_textract.types.blueprint_items.BlueprintItems"
    """<p>The blueprints used to extract custom structured output.</p>"""
    fallback_blueprints: NotRequired[
        "capo_textract.types.fallback_blueprint_items.FallbackBlueprintItems"
    ]
    """<p>The blueprint used when a document does not match any of the primary blueprints. Requires at least one blueprint in <code>Blueprints</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CustomConfiguration) -> dict:
    out: dict = {}
    import capo_textract.types.blueprint_items

    out["Blueprints"] = capo_textract.types.blueprint_items._serialize_aws_json_1_1(
        value["blueprints"]
    )
    if "fallback_blueprints" in value:
        import capo_textract.types.fallback_blueprint_items

        out["FallbackBlueprints"] = (
            capo_textract.types.fallback_blueprint_items._serialize_aws_json_1_1(
                value["fallback_blueprints"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> CustomConfiguration:
    out: CustomConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Blueprints") is not None:
        import capo_textract.types.blueprint_items

        out["blueprints"] = (
            capo_textract.types.blueprint_items._deserialize_aws_json_1_1(
                data["Blueprints"]
            )
        )
    else:
        out["blueprints"] = []
    if data.get("FallbackBlueprints") is not None:
        import capo_textract.types.fallback_blueprint_items

        out["fallback_blueprints"] = (
            capo_textract.types.fallback_blueprint_items._deserialize_aws_json_1_1(
                data["FallbackBlueprints"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CustomConfiguration) -> dict:
    out: dict = {}
    import capo_textract.types.blueprint_items

    out["Blueprints"] = capo_textract.types.blueprint_items._serialize_cbor(
        value["blueprints"]
    )
    if "fallback_blueprints" in value:
        import capo_textract.types.fallback_blueprint_items

        out["FallbackBlueprints"] = (
            capo_textract.types.fallback_blueprint_items._serialize_cbor(
                value["fallback_blueprints"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> CustomConfiguration:
    out: CustomConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Blueprints") is not None:
        import capo_textract.types.blueprint_items

        out["blueprints"] = capo_textract.types.blueprint_items._deserialize_cbor(
            data["Blueprints"]
        )
    else:
        out["blueprints"] = []
    if data.get("FallbackBlueprints") is not None:
        import capo_textract.types.fallback_blueprint_items

        out["fallback_blueprints"] = (
            capo_textract.types.fallback_blueprint_items._deserialize_cbor(
                data["FallbackBlueprints"]
            )
        )
    return out
