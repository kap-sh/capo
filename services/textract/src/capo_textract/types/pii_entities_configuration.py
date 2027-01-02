"""Generated from Smithy shape ``com.amazonaws.textract#PIIEntitiesConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.pii_entity_types
    import capo_textract.types.pii_redaction_mask_mode


class PIIEntitiesConfiguration(TypedDict, closed=True):
    pii_entity_types: "capo_textract.types.pii_entity_types.PIIEntityTypes"
    """<p>The list of PII entity types to detect. Each type can appear only once.</p>"""
    redaction_mask_mode: (
        "capo_textract.types.pii_redaction_mask_mode.PIIRedactionMaskMode"
    )
    """<p>How detected PII is masked in the redacted output.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PIIEntitiesConfiguration) -> dict:
    out: dict = {}
    import capo_textract.types.pii_entity_types

    out["PiiEntityTypes"] = (
        capo_textract.types.pii_entity_types._serialize_aws_json_1_1(
            value["pii_entity_types"]
        )
    )
    import capo_textract.types.pii_redaction_mask_mode

    out["RedactionMaskMode"] = (
        capo_textract.types.pii_redaction_mask_mode._serialize_aws_json_1_1(
            value["redaction_mask_mode"]
        )
    )
    return out


def _deserialize_aws_json_1_1(data: dict) -> PIIEntitiesConfiguration:
    out: PIIEntitiesConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("PiiEntityTypes") is not None:
        import capo_textract.types.pii_entity_types

        out["pii_entity_types"] = (
            capo_textract.types.pii_entity_types._deserialize_aws_json_1_1(
                data["PiiEntityTypes"]
            )
        )
    else:
        out["pii_entity_types"] = []
    if data.get("RedactionMaskMode") is not None:
        import capo_textract.types.pii_redaction_mask_mode

        out["redaction_mask_mode"] = (
            capo_textract.types.pii_redaction_mask_mode._deserialize_aws_json_1_1(
                data["RedactionMaskMode"]
            )
        )
    else:
        import typing

        out["redaction_mask_mode"] = typing.cast(
            "capo_textract.types.pii_redaction_mask_mode.PIIRedactionMaskMode", ""
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PIIEntitiesConfiguration) -> dict:
    out: dict = {}
    import capo_textract.types.pii_entity_types

    out["PiiEntityTypes"] = capo_textract.types.pii_entity_types._serialize_cbor(
        value["pii_entity_types"]
    )
    import capo_textract.types.pii_redaction_mask_mode

    out["RedactionMaskMode"] = (
        capo_textract.types.pii_redaction_mask_mode._serialize_cbor(
            value["redaction_mask_mode"]
        )
    )
    return out


def _deserialize_cbor(data: dict) -> PIIEntitiesConfiguration:
    out: PIIEntitiesConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("PiiEntityTypes") is not None:
        import capo_textract.types.pii_entity_types

        out["pii_entity_types"] = (
            capo_textract.types.pii_entity_types._deserialize_cbor(
                data["PiiEntityTypes"]
            )
        )
    else:
        out["pii_entity_types"] = []
    if data.get("RedactionMaskMode") is not None:
        import capo_textract.types.pii_redaction_mask_mode

        out["redaction_mask_mode"] = (
            capo_textract.types.pii_redaction_mask_mode._deserialize_cbor(
                data["RedactionMaskMode"]
            )
        )
    else:
        import typing

        out["redaction_mask_mode"] = typing.cast(
            "capo_textract.types.pii_redaction_mask_mode.PIIRedactionMaskMode", ""
        )
    return out
