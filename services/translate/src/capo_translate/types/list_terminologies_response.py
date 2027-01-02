"""Generated from Smithy shape ``com.amazonaws.translate#ListTerminologiesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_translate.types.next_token
    import capo_translate.types.terminology_properties_list


class ListTerminologiesResponse(TypedDict, closed=True):
    terminology_properties_list: NotRequired[
        "capo_translate.types.terminology_properties_list.TerminologyPropertiesList"
    ]
    """<p>The properties list of the custom terminologies returned on the list request.</p>"""
    next_token: NotRequired["capo_translate.types.next_token.NextToken"]
    """<p> If the response to the ListTerminologies was truncated, the NextToken fetches the next group of custom terminologies.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTerminologiesResponse:
    out: ListTerminologiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("TerminologyPropertiesList") is not None:
        import capo_translate.types.terminology_properties_list

        out["terminology_properties_list"] = (
            capo_translate.types.terminology_properties_list._deserialize_aws_json_1_1(
                data["TerminologyPropertiesList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListTerminologiesResponse:
    out: ListTerminologiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("TerminologyPropertiesList") is not None:
        import capo_translate.types.terminology_properties_list

        out["terminology_properties_list"] = (
            capo_translate.types.terminology_properties_list._deserialize_cbor(
                data["TerminologyPropertiesList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
