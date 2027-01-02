"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#DescribeApplicationsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.application_names_list


class DescribeApplicationsMessage(TypedDict, closed=True):
    application_names: NotRequired[
        "capo_elastic_beanstalk.types.application_names_list.ApplicationNamesList"
    ]
    """<p>If specified, Elastic Beanstalk restricts the returned descriptions to only include those with the specified names.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeApplicationsMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "application_names" in value:
        import capo_elastic_beanstalk.types.application_names_list

        capo_elastic_beanstalk.types.application_names_list._serialize_query(
            value["application_names"], pairs, f"{key_prefix}ApplicationNames"
        )
