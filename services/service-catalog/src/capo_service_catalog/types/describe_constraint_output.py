"""Generated from Smithy shape ``com.amazonaws.servicecatalog#DescribeConstraintOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.constraint_detail
    import capo_service_catalog.types.constraint_parameters
    import capo_service_catalog.types.status


class DescribeConstraintOutput(TypedDict, closed=True):
    constraint_detail: NotRequired[
        "capo_service_catalog.types.constraint_detail.ConstraintDetail"
    ]
    """<p>Information about the constraint.</p>"""
    constraint_parameters: NotRequired[
        "capo_service_catalog.types.constraint_parameters.ConstraintParameters"
    ]
    """<p>The constraint parameters.</p>"""
    status: NotRequired["capo_service_catalog.types.status.Status"]
    """<p>The status of the current request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeConstraintOutput:
    out: DescribeConstraintOutput = {}  # type: ignore[typeddict-item]
    if data.get("ConstraintDetail") is not None:
        import capo_service_catalog.types.constraint_detail

        out["constraint_detail"] = (
            capo_service_catalog.types.constraint_detail._deserialize_aws_json_1_1(
                data["ConstraintDetail"]
            )
        )
    if data.get("ConstraintParameters") is not None:
        out["constraint_parameters"] = data["ConstraintParameters"]
    if data.get("Status") is not None:
        import capo_service_catalog.types.status

        out["status"] = capo_service_catalog.types.status._deserialize_aws_json_1_1(
            data["Status"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeConstraintOutput:
    out: DescribeConstraintOutput = {}  # type: ignore[typeddict-item]
    if data.get("ConstraintDetail") is not None:
        import capo_service_catalog.types.constraint_detail

        out["constraint_detail"] = (
            capo_service_catalog.types.constraint_detail._deserialize_cbor(
                data["ConstraintDetail"]
            )
        )
    if data.get("ConstraintParameters") is not None:
        out["constraint_parameters"] = data["ConstraintParameters"]
    if data.get("Status") is not None:
        import capo_service_catalog.types.status

        out["status"] = capo_service_catalog.types.status._deserialize_cbor(
            data["Status"]
        )
    return out
