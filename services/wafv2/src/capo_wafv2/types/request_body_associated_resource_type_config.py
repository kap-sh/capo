"""Generated from Smithy shape ``com.amazonaws.wafv2#RequestBodyAssociatedResourceTypeConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.size_inspection_limit


class RequestBodyAssociatedResourceTypeConfig(TypedDict, closed=True):
    default_size_inspection_limit: (
        "capo_wafv2.types.size_inspection_limit.SizeInspectionLimit"
    )
    """<p>Specifies the maximum size of the web request body component that an associated Application Load Balancer, CloudFront, API Gateway, Amazon Cognito, App Runner, Verified Access, or Elastic Load Balancing for Envoy resource should send to WAF for inspection. This applies to statements in the web ACL that inspect the body or JSON body. </p> <p>You can specify <code>KB_8</code> only for Application Load Balancer, with the <code>APPLICATION_LOAD_BALANCER</code> resource type. </p> <p>Default: <code>8 KB (8,192 bytes)</code> for Application Load Balancer and <code>16 KB (16,384 bytes)</code> for the other resource types</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RequestBodyAssociatedResourceTypeConfig) -> dict:
    out: dict = {}
    import capo_wafv2.types.size_inspection_limit

    out["DefaultSizeInspectionLimit"] = (
        capo_wafv2.types.size_inspection_limit._serialize_aws_json_1_1(
            value["default_size_inspection_limit"]
        )
    )
    return out


def _deserialize_aws_json_1_1(data: dict) -> RequestBodyAssociatedResourceTypeConfig:
    out: RequestBodyAssociatedResourceTypeConfig = {}  # type: ignore[typeddict-item]
    if data.get("DefaultSizeInspectionLimit") is not None:
        import capo_wafv2.types.size_inspection_limit

        out["default_size_inspection_limit"] = (
            capo_wafv2.types.size_inspection_limit._deserialize_aws_json_1_1(
                data["DefaultSizeInspectionLimit"]
            )
        )
    else:
        import typing

        out["default_size_inspection_limit"] = typing.cast(
            "capo_wafv2.types.size_inspection_limit.SizeInspectionLimit", ""
        )
    return out
