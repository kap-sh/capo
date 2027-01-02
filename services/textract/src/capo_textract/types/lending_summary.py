"""Generated from Smithy shape ``com.amazonaws.textract#LendingSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.document_group_list
    import capo_textract.types.undetected_document_type_list


class LendingSummary(TypedDict, closed=True):
    document_groups: NotRequired[
        "capo_textract.types.document_group_list.DocumentGroupList"
    ]
    """<p>Contains an array of all DocumentGroup objects.</p>"""
    undetected_document_types: NotRequired[
        "capo_textract.types.undetected_document_type_list.UndetectedDocumentTypeList"
    ]
    """<p>UndetectedDocumentTypes.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LendingSummary:
    out: LendingSummary = {}  # type: ignore[typeddict-item]
    if data.get("DocumentGroups") is not None:
        import capo_textract.types.document_group_list

        out["document_groups"] = (
            capo_textract.types.document_group_list._deserialize_aws_json_1_1(
                data["DocumentGroups"]
            )
        )
    if data.get("UndetectedDocumentTypes") is not None:
        import capo_textract.types.undetected_document_type_list

        out["undetected_document_types"] = (
            capo_textract.types.undetected_document_type_list._deserialize_aws_json_1_1(
                data["UndetectedDocumentTypes"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> LendingSummary:
    out: LendingSummary = {}  # type: ignore[typeddict-item]
    if data.get("DocumentGroups") is not None:
        import capo_textract.types.document_group_list

        out["document_groups"] = (
            capo_textract.types.document_group_list._deserialize_cbor(
                data["DocumentGroups"]
            )
        )
    if data.get("UndetectedDocumentTypes") is not None:
        import capo_textract.types.undetected_document_type_list

        out["undetected_document_types"] = (
            capo_textract.types.undetected_document_type_list._deserialize_cbor(
                data["UndetectedDocumentTypes"]
            )
        )
    return out
