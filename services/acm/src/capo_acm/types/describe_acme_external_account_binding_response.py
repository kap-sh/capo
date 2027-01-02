"""Generated from Smithy shape ``com.amazonaws.acm#DescribeAcmeExternalAccountBindingResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.acme_external_account_binding


class DescribeAcmeExternalAccountBindingResponse(TypedDict, closed=True):
    external_account_binding: NotRequired[
        "capo_acm.types.acme_external_account_binding.AcmeExternalAccountBinding"
    ]
    """<p>The external account binding details.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeAcmeExternalAccountBindingResponse:
    out: DescribeAcmeExternalAccountBindingResponse = {}  # type: ignore[typeddict-item]
    if data.get("ExternalAccountBinding") is not None:
        import capo_acm.types.acme_external_account_binding

        out["external_account_binding"] = (
            capo_acm.types.acme_external_account_binding._deserialize_aws_json_1_1(
                data["ExternalAccountBinding"]
            )
        )
    return out
