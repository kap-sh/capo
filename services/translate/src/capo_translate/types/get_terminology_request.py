"""Generated from Smithy shape ``com.amazonaws.translate#GetTerminologyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_translate.types.resource_name
    import capo_translate.types.terminology_data_format


class GetTerminologyRequest(TypedDict, closed=True):
    name: "capo_translate.types.resource_name.ResourceName"
    """<p>The name of the custom terminology being retrieved.</p>"""
    terminology_data_format: NotRequired[
        "capo_translate.types.terminology_data_format.TerminologyDataFormat"
    ]
    """<p>The data format of the custom terminology being retrieved.</p> <p>If you don't specify this parameter, Amazon Translate returns a file with the same format as the file that was imported to create the terminology. </p> <p>If you specify this parameter when you retrieve a multi-directional terminology resource, you must specify the same format as the input file that was imported to create it. Otherwise, Amazon Translate throws an error.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetTerminologyRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "terminology_data_format" in value:
        import capo_translate.types.terminology_data_format

        out["TerminologyDataFormat"] = (
            capo_translate.types.terminology_data_format._serialize_aws_json_1_1(
                value["terminology_data_format"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetTerminologyRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "terminology_data_format" in value:
        import capo_translate.types.terminology_data_format

        out["TerminologyDataFormat"] = (
            capo_translate.types.terminology_data_format._serialize_cbor(
                value["terminology_data_format"]
            )
        )
    return out
