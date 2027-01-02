"""Generated from Smithy shape ``com.amazonaws.iam#GetHumanReadableSummaryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.locale_type


class GetHumanReadableSummaryRequest(TypedDict, closed=True):
    entity_arn: "capo_iam.types.arn_type.arnType"
    """<p>Arn of the entity to be summarized. At this time, the only supported entity type is <code>delegation-request</code> </p>"""
    locale: NotRequired["capo_iam.types.locale_type.localeType"]
    """<p>A string representing the locale to use for the summary generation. The supported locale strings are based on the <a href="/awsconsolehelpdocs/latest/gsg/change-language.html#supported-languages"> Supported languages of the Amazon Web Services Management Console </a>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetHumanReadableSummaryRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}EntityArn", str(value["entity_arn"])))
    if "locale" in value:
        pairs.append((f"{key_prefix}Locale", str(value["locale"])))
