"""Generated from Smithy shape ``com.amazonaws.textract#SensitiveDataConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.pii_entities_configuration
    import capo_textract.types.sensitive_data_detection_mode


class SensitiveDataConfiguration(TypedDict, closed=True):
    detection_mode: (
        "capo_textract.types.sensitive_data_detection_mode.SensitiveDataDetectionMode"
    )
    """<p>The detection mode. Valid values:</p> <ul> <li> <p> <code>DETECTION</code> - Only detects sensitive data.</p> </li> <li> <p> <code>DETECTION_AND_REDACTION</code> - Detects and redacts sensitive data in the output.</p> </li> <li> <p> <code>DISABLED</code> - Does not detect sensitive data.</p> </li> </ul>"""
    pii_entities_configuration: NotRequired[
        "capo_textract.types.pii_entities_configuration.PIIEntitiesConfiguration"
    ]
    """<p>The configuration that specifies which PII entity types to detect and how to mask them. If you omit it, Amazon Textract detects all PII entity types (<code>ALL</code>) and masks them with <code>ENTITY_TYPE</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SensitiveDataConfiguration) -> dict:
    out: dict = {}
    import capo_textract.types.sensitive_data_detection_mode

    out["DetectionMode"] = (
        capo_textract.types.sensitive_data_detection_mode._serialize_aws_json_1_1(
            value["detection_mode"]
        )
    )
    if "pii_entities_configuration" in value:
        import capo_textract.types.pii_entities_configuration

        out["PiiEntitiesConfiguration"] = (
            capo_textract.types.pii_entities_configuration._serialize_aws_json_1_1(
                value["pii_entities_configuration"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> SensitiveDataConfiguration:
    out: SensitiveDataConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("DetectionMode") is not None:
        import capo_textract.types.sensitive_data_detection_mode

        out["detection_mode"] = (
            capo_textract.types.sensitive_data_detection_mode._deserialize_aws_json_1_1(
                data["DetectionMode"]
            )
        )
    else:
        import typing

        out["detection_mode"] = typing.cast(
            "capo_textract.types.sensitive_data_detection_mode.SensitiveDataDetectionMode",
            "",
        )
    if data.get("PiiEntitiesConfiguration") is not None:
        import capo_textract.types.pii_entities_configuration

        out["pii_entities_configuration"] = (
            capo_textract.types.pii_entities_configuration._deserialize_aws_json_1_1(
                data["PiiEntitiesConfiguration"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SensitiveDataConfiguration) -> dict:
    out: dict = {}
    import capo_textract.types.sensitive_data_detection_mode

    out["DetectionMode"] = (
        capo_textract.types.sensitive_data_detection_mode._serialize_cbor(
            value["detection_mode"]
        )
    )
    if "pii_entities_configuration" in value:
        import capo_textract.types.pii_entities_configuration

        out["PiiEntitiesConfiguration"] = (
            capo_textract.types.pii_entities_configuration._serialize_cbor(
                value["pii_entities_configuration"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> SensitiveDataConfiguration:
    out: SensitiveDataConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("DetectionMode") is not None:
        import capo_textract.types.sensitive_data_detection_mode

        out["detection_mode"] = (
            capo_textract.types.sensitive_data_detection_mode._deserialize_cbor(
                data["DetectionMode"]
            )
        )
    else:
        import typing

        out["detection_mode"] = typing.cast(
            "capo_textract.types.sensitive_data_detection_mode.SensitiveDataDetectionMode",
            "",
        )
    if data.get("PiiEntitiesConfiguration") is not None:
        import capo_textract.types.pii_entities_configuration

        out["pii_entities_configuration"] = (
            capo_textract.types.pii_entities_configuration._deserialize_cbor(
                data["PiiEntitiesConfiguration"]
            )
        )
    return out
