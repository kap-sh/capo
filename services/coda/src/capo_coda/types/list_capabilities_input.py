"""Generated from Smithy shape ``com.amazonaws.coda#ListCapabilitiesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.capability_type_filter_list
    import capo_coda.types.next_token
    import capo_coda.types.owner_type
    import capo_coda.types.string_filter_list


class ListCapabilitiesInput(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>The maximum number of results to return per page. If you do not specify this parameter, the default is 50. A page can contain fewer results, or none, when more are available.</p>"""
    next_token: NotRequired["capo_coda.types.next_token.NextToken"]
    """<p>The pagination token returned by a previous request. Use it with the same request parameters. If the token is expired or not valid, the request fails.</p>"""
    owner_type: "capo_coda.types.owner_type.OwnerType"
    """<p>The ownership scope to list. <code>SERVICE_PROVIDER</code> lists your capabilities, and <code>AWS_MANAGED</code> lists Amazon Web Services managed capabilities.</p>"""
    name: NotRequired["capo_coda.types.string_filter_list.StringFilterList"]
    """<p>A filter that returns only capabilities whose name contains the specified value (case-sensitive). The value can have up to 128 characters. This filter accepts the <code>CONTAINS</code> comparison.</p>"""
    type: NotRequired[
        "capo_coda.types.capability_type_filter_list.CapabilityTypeFilterList"
    ]
    """<p>A filter that returns only capabilities of the specified type. This filter accepts the <code>EQUALS</code> comparison.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListCapabilitiesInput) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    import capo_coda.types.owner_type

    out["OwnerType"] = capo_coda.types.owner_type.serialize_aws_json_1_0(
        value["owner_type"]
    )
    if "name" in value:
        import capo_coda.types.string_filter_list

        out["Name"] = capo_coda.types.string_filter_list.serialize_aws_json_1_0(
            value["name"]
        )
    if "type" in value:
        import capo_coda.types.capability_type_filter_list

        out["Type"] = (
            capo_coda.types.capability_type_filter_list.serialize_aws_json_1_0(
                value["type"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> ListCapabilitiesInput:
    out: ListCapabilitiesInput = {}  # type: ignore[typeddict-item]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("OwnerType") is not None:
        import capo_coda.types.owner_type

        out["owner_type"] = capo_coda.types.owner_type.deserialize_aws_json_1_0(
            data["OwnerType"]
        )
    else:
        import typing

        out["owner_type"] = typing.cast("capo_coda.types.owner_type.OwnerType", "")
    if data.get("Name") is not None:
        import capo_coda.types.string_filter_list

        out["name"] = capo_coda.types.string_filter_list.deserialize_aws_json_1_0(
            data["Name"]
        )
    if data.get("Type") is not None:
        import capo_coda.types.capability_type_filter_list

        out["type"] = (
            capo_coda.types.capability_type_filter_list.deserialize_aws_json_1_0(
                data["Type"]
            )
        )
    return out
