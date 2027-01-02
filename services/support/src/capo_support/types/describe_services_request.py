"""Generated from Smithy shape ``com.amazonaws.support#DescribeServicesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_support.types.language
    import capo_support.types.nullable_boolean_type
    import capo_support.types.service_code_list


class DescribeServicesRequest(TypedDict, closed=True):
    service_code_list: NotRequired[
        "capo_support.types.service_code_list.ServiceCodeList"
    ]
    """<p>A JSON-formatted list of service codes available for Amazon Web Services services.</p>"""
    language: NotRequired["capo_support.types.language.Language"]
    """<p>The language in which Amazon Web Services Support handles the case. Amazon Web Services Support currently supports Chinese (“zh”), English ("en"), Japanese ("ja") , Chinese ("zh"), Spanish ("es"), Portuguese ("pt"), French ("fr"), Korean (“ko”), and Turkish ("tr"). You must specify the ISO 639-1 code for the <code>language</code> parameter if you want support in that language.</p>"""
    dry_run: NotRequired["capo_support.types.nullable_boolean_type.NullableBooleanType"]
    """<p>Specifies whether to validate the request without actually returning the list of services. When set to <code>true</code>, the request is validated but no services are returned, and the operation returns a <code>DryRunOperationException</code>. When omitted or set to <code>false</code>, the request runs normally.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeServicesRequest) -> dict:
    out: dict = {}
    if "service_code_list" in value:
        import capo_support.types.service_code_list

        out["serviceCodeList"] = (
            capo_support.types.service_code_list._serialize_aws_json_1_1(
                value["service_code_list"]
            )
        )
    if "language" in value:
        out["language"] = value["language"]
    if "dry_run" in value:
        out["dryRun"] = value["dry_run"]
    return out
