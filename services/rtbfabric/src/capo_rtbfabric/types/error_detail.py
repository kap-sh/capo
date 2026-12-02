"""Generated from Smithy shape ``com.amazonaws.rtbfabric#ErrorDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.aws_resource_id_list
    import capo_rtbfabric.types.error_code


class ErrorDetail(TypedDict, closed=True):
    code: "capo_rtbfabric.types.error_code.ErrorCode"
    """<p>The error code for what failed.</p>"""
    message: "str"
    """<p>A description of the failure.</p>"""
    resource_ids: NotRequired[
        "capo_rtbfabric.types.aws_resource_id_list.AwsResourceIdList"
    ]
    """<p>The IDs of the resources involved, such as a subnet or security group.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ErrorDetail) -> dict:
    out: dict = {}
    import capo_rtbfabric.types.error_code

    out["code"] = capo_rtbfabric.types.error_code.serialize_json(value["code"])
    out["message"] = value["message"]
    if "resource_ids" in value:
        import capo_rtbfabric.types.aws_resource_id_list

        out["resourceIds"] = capo_rtbfabric.types.aws_resource_id_list.serialize_json(
            value["resource_ids"]
        )
    return out


def deserialize_json(data: dict) -> ErrorDetail:
    out: ErrorDetail = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        import capo_rtbfabric.types.error_code

        out["code"] = capo_rtbfabric.types.error_code.deserialize_json(data["code"])
    else:
        import typing

        out["code"] = typing.cast("capo_rtbfabric.types.error_code.ErrorCode", "")
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("resourceIds") is not None:
        import capo_rtbfabric.types.aws_resource_id_list

        out["resource_ids"] = (
            capo_rtbfabric.types.aws_resource_id_list.deserialize_json(
                data["resourceIds"]
            )
        )
    return out
