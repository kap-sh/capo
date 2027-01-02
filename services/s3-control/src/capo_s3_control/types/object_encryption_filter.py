"""Generated from Smithy shape ``com.amazonaws.s3control#ObjectEncryptionFilter``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_s3_control._protocol.xml import Element, SubElement
from capo_s3_control.errors import DeserializationError, SerializationError
from capo_s3_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_s3_control.types.dssekms_filter
    import capo_s3_control.types.not_sse_filter
    import capo_s3_control.types.ssec_filter
    import capo_s3_control.types.ssekms_filter
    import capo_s3_control.types.sses3_filter


class ObjectEncryptionFilterSSES3Member(TypedDict, closed=True):
    SSES3: "capo_s3_control.types.sses3_filter.SSES3Filter"


class ObjectEncryptionFilterSSEKMSMember(TypedDict, closed=True):
    SSEKMS: "capo_s3_control.types.ssekms_filter.SSEKMSFilter"


class ObjectEncryptionFilterDSSEKMSMember(TypedDict, closed=True):
    DSSEKMS: "capo_s3_control.types.dssekms_filter.DSSEKMSFilter"


class ObjectEncryptionFilterSSECMember(TypedDict, closed=True):
    SSEC: "capo_s3_control.types.ssec_filter.SSECFilter"


class ObjectEncryptionFilterNOTSSEMember(TypedDict, closed=True):
    NOTSSE: "capo_s3_control.types.not_sse_filter.NotSSEFilter"


ObjectEncryptionFilter: TypeAlias = (
    ObjectEncryptionFilterSSES3Member
    | ObjectEncryptionFilterSSEKMSMember
    | ObjectEncryptionFilterDSSEKMSMember
    | ObjectEncryptionFilterSSECMember
    | ObjectEncryptionFilterNOTSSEMember
    | UnknownUnionMember
)


# --- restXml ser/de ---
def _serialize_xml(value: ObjectEncryptionFilter, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "$unknown" in value:
        raise SerializationError(
            f"ObjectEncryptionFilter: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "SSES3" in value:
        import capo_s3_control.types.sses3_filter

        capo_s3_control.types.sses3_filter._serialize_xml(value["SSES3"], el, "SSE-S3")
    elif "SSEKMS" in value:
        import capo_s3_control.types.ssekms_filter

        capo_s3_control.types.ssekms_filter._serialize_xml(
            value["SSEKMS"], el, "SSE-KMS"
        )
    elif "DSSEKMS" in value:
        import capo_s3_control.types.dssekms_filter

        capo_s3_control.types.dssekms_filter._serialize_xml(
            value["DSSEKMS"], el, "DSSE-KMS"
        )
    elif "SSEC" in value:
        import capo_s3_control.types.ssec_filter

        capo_s3_control.types.ssec_filter._serialize_xml(value["SSEC"], el, "SSE-C")
    elif "NOTSSE" in value:
        import capo_s3_control.types.not_sse_filter

        capo_s3_control.types.not_sse_filter._serialize_xml(
            value["NOTSSE"], el, "NOT-SSE"
        )
    else:
        raise SerializationError("ObjectEncryptionFilter: no variant present")


def _deserialize_xml(el: Element) -> ObjectEncryptionFilter:
    for child in el:
        if child.tag == "SSE-S3":
            import capo_s3_control.types.sses3_filter

            return {"SSES3": capo_s3_control.types.sses3_filter._deserialize_xml(child)}
        elif child.tag == "SSE-KMS":
            import capo_s3_control.types.ssekms_filter

            return {
                "SSEKMS": capo_s3_control.types.ssekms_filter._deserialize_xml(child)
            }
        elif child.tag == "DSSE-KMS":
            import capo_s3_control.types.dssekms_filter

            return {
                "DSSEKMS": capo_s3_control.types.dssekms_filter._deserialize_xml(child)
            }
        elif child.tag == "SSE-C":
            import capo_s3_control.types.ssec_filter

            return {"SSEC": capo_s3_control.types.ssec_filter._deserialize_xml(child)}
        elif child.tag == "NOT-SSE":
            import capo_s3_control.types.not_sse_filter

            return {
                "NOTSSE": capo_s3_control.types.not_sse_filter._deserialize_xml(child)
            }
        else:
            return {"$unknown": {"name": child.tag}}
    raise DeserializationError("ObjectEncryptionFilter: no recognized variant element")
